"""Bundle-Registry und Volltextindex (SQLite FTS5, BM25-Ranking).

Bundles werden in registry.yaml eingetragen (per CLI oder von Hand) –
nie im Code. Der Index wird beim Start im Speicher gebaut (~600 Dateien < 1 s)
und neu gebaut, sobald sich registry.yaml ändert.
"""
from __future__ import annotations

import re
import sqlite3
import threading
from dataclasses import dataclass
from pathlib import Path

import yaml

from .okf import Concept, bundle_freshness, load_bundle

SOLUTION_DIR = Path(__file__).resolve().parent.parent
REPO_DIR = SOLUTION_DIR.parent
REGISTRY_FILE = SOLUTION_DIR / "registry.yaml"
SYNONYM_FILE = SOLUTION_DIR / "synonyme.yaml"


@dataclass
class Bundle:
    id: str
    path: Path
    team: str
    description: str
    kind: str                 # "account" | "portfolio" | ...
    concepts: dict[str, Concept]
    aliases: dict[str, str]   # alter Pfad -> aktuelle Konzept-ID
    freshness: str | None
    warnings: list[str]

    @property
    def size(self) -> int:
        return len(self.concepts)

    def info(self) -> dict:
        levels: dict[str, int] = {}
        for c in self.concepts.values():
            levels[c.sensitivity] = levels.get(c.sensitivity, 0) + 1
        return {
            "id": self.id, "team": self.team, "description": self.description,
            "kind": self.kind, "concepts": self.size, "updated": self.freshness,
            "sensitivity": levels,
        }


# ---------------------------------------------------------------- Registry-Datei

def read_registry() -> list[dict]:
    if not REGISTRY_FILE.exists():
        return []
    data = yaml.safe_load(REGISTRY_FILE.read_text(encoding="utf-8")) or {}
    return data.get("bundles", []) or []


def add_to_registry(bundle_id: str, path: str, team: str = "", description: str = "") -> dict:
    """Bundle registrieren (oder Eintrag aktualisieren). Reine Datenänderung."""
    p = Path(path).resolve()
    if not p.exists():
        p = (REPO_DIR / path).resolve()
    if not (p / "index.md").exists():
        raise ValueError(f"Kein OKF-Bundle: {p} hat keine index.md")
    try:
        rel = p.relative_to(REPO_DIR).as_posix()
    except ValueError:
        rel = p.as_posix()
    entries = [e for e in read_registry() if e.get("id") != bundle_id]
    entry = {"id": bundle_id, "path": rel}
    if team:
        entry["team"] = team
    if description:
        entry["description"] = description
    entries.append(entry)
    entries.sort(key=lambda e: e["id"])
    REGISTRY_FILE.write_text(
        "# Registrierte Knowledge Bundles. Hinzufügen: python -m kb.cli add <id> <pfad>\n"
        + yaml.safe_dump({"bundles": entries}, sort_keys=False, allow_unicode=True),
        encoding="utf-8",
    )
    return entry


def remove_from_registry(bundle_id: str) -> bool:
    entries = read_registry()
    rest = [e for e in entries if e.get("id") != bundle_id]
    if len(rest) == len(entries):
        return False
    REGISTRY_FILE.write_text(yaml.safe_dump({"bundles": rest}, sort_keys=False, allow_unicode=True), encoding="utf-8")
    return True


def _derive_description(concepts: dict[str, Concept]) -> str:
    """Beschreibung aus dem Bundle selbst ableiten, falls nicht registriert."""
    for cid in ("overview/portfolio-overview", "profile/company-profile"):
        if cid in concepts:
            d = concepts[cid].meta.get("description")
            if d:
                return str(d)
    return ""


def _derive_team(bundle_id: str, concepts: dict[str, Concept]) -> str:
    c = concepts.get("overview/portfolio-team")
    if c:
        return str(c.title)
    if bundle_id.startswith("account/"):
        return f"Account-Team {bundle_id.split('/', 1)[1].capitalize()}"
    return ""


# ---------------------------------------------------------------- Deutsch → Englisch

_syn_cache: dict = {"mtime": None, "terms": {}}


def _synonyms() -> dict[str, list[str]]:
    """Glossar aus synonyme.yaml, neu gelesen, sobald sich die Datei ändert. Fehlt sie: leer."""
    try:
        m = SYNONYM_FILE.stat().st_mtime
        if m != _syn_cache["mtime"]:
            data = yaml.safe_load(SYNONYM_FILE.read_text(encoding="utf-8")) or {}
            _syn_cache["terms"] = {str(k).lower(): [str(v) for v in ([vals] if isinstance(vals, str) else vals or [])]
                                   for k, vals in (data.get("begriffe") or {}).items()}
            _syn_cache["mtime"] = m
    except (OSError, yaml.YAMLError, AttributeError):
        return {}
    return _syn_cache["terms"]


def expand_query(q: str) -> str:
    """Hängt englische Begriffe für deutsche Wörter an (Bundles sind englisch).
    Ganze Wörter und Mehrwort-Begriffe („rund um die uhr“); Schlüssel ab 5 Buchstaben
    auch als Wortteil („Mitarbeiterschulung“ → schulung → training). Englisches bleibt unverändert."""
    terms = _synonyms()
    if not terms or not q.strip():
        return q
    low = " " + " ".join(re.findall(r"\w+", q.lower())) + " "
    words = set(low.split())
    extra: list[str] = []
    for key, vals in terms.items():
        if " " in key:
            hit = f" {key} " in low
        else:
            hit = key in words or (len(key) >= 5 and any(key in w for w in words if len(w) > len(key)))
        if hit:
            extra += [v for v in vals if v.lower() not in words and v not in extra]
    if not extra:
        return q
    return q + " " + " ".join(v if re.fullmatch(r"\w+", v) else f'"{v}"' for v in extra)


# ---------------------------------------------------------------- Index

def _fts_query(q: str) -> str:
    """Nutzereingabe in eine sichere FTS5-Abfrage übersetzen.
    "in Anführungszeichen" = Phrase, sonst Wörter mit OR (BM25 belohnt mehr Treffer)."""
    parts = []
    for phrase in re.findall(r'"([^"]+)"', q):
        words = re.findall(r"\w+", phrase)
        if words:
            parts.append('"' + " ".join(words) + '"')
    rest = re.sub(r'"[^"]*"', " ", q)
    words = [w for w in re.findall(r"\w+", rest) if len(w) > 1]
    parts += [f'"{w}"' for w in words]
    # Mehrwortanfrage zusätzlich als Phrase -> exakte Treffer steigen nach oben
    if len(words) > 1:
        parts.append('"' + " ".join(words) + '"')
    return " OR ".join(parts)


def fts_row(uid: str, bundle_id: str, title: str, meta: dict, body: str) -> tuple:
    tags = meta.get("tags") or []
    return (uid, bundle_id, title, str(meta.get("description") or ""),
            " ".join(map(str, tags)) if isinstance(tags, list) else str(tags), body)


def build_fts(rows: list[tuple]) -> sqlite3.Connection:
    """Volltextindex im Speicher: (uid, bundle, title, description, tags, body) je Konzept."""
    db = sqlite3.connect(":memory:", check_same_thread=False)
    db.execute(
        "CREATE VIRTUAL TABLE fts USING fts5("
        "uid UNINDEXED, bundle UNINDEXED, title, description, tags, body,"
        "tokenize='porter unicode61')"
    )
    db.executemany("INSERT INTO fts VALUES (?,?,?,?,?,?)", rows)
    return db


def query_fts(db: sqlite3.Connection, lock, query: str, bundles: list[str] | None, limit: int) -> list[dict]:
    """BM25-Suche (deutsche Begriffe werden ergänzt). bundles=None: alle, []: keine."""
    fq = _fts_query(expand_query(query))
    if not fq:
        return []
    sql = ("SELECT uid, bundle, bm25(fts, 0, 0, 8.0, 4.0, 4.0, 1.0) AS score, "
           "snippet(fts, 5, '**', '**', ' … ', 24) FROM fts WHERE fts MATCH ?")
    args: list = [fq]
    if bundles is not None:
        if not bundles:
            return []
        sql += f" AND bundle IN ({','.join('?' * len(bundles))})"
        args += bundles
    sql += " ORDER BY score LIMIT ?"
    args.append(limit)
    with lock:
        try:
            rows = db.execute(sql, args).fetchall()
        except sqlite3.OperationalError:
            return []
    return [{"uid": u, "bundle": b, "score": round(-s, 3), "snippet": sn} for u, b, s, sn in rows]


class Platform:
    """Alle registrierten Bundles + Suchindex. Thread-sicher genug für Streamlit/MCP."""

    def __init__(self):
        self._lock = threading.Lock()
        self._mtime = None
        self.bundles: dict[str, Bundle] = {}
        self.errors: list[str] = []
        self.db: sqlite3.Connection | None = None
        self.reload()

    # -- Laden
    def reload_if_changed(self):
        m = REGISTRY_FILE.stat().st_mtime if REGISTRY_FILE.exists() else None
        if m != self._mtime:
            self.reload()

    def reload(self):
        with self._lock:
            self._mtime = REGISTRY_FILE.stat().st_mtime if REGISTRY_FILE.exists() else None
            bundles, errors = {}, []
            for e in read_registry():
                bid, path = e.get("id"), e.get("path")
                root = (REPO_DIR / path) if path else None
                if not bid or not root or not root.is_dir():
                    errors.append(f"Registry-Eintrag ungültig oder Ordner fehlt: {e}")
                    continue
                concepts, warnings = load_bundle(bid, root)
                cmap = {c.id: c for c in concepts}
                aliases = {}
                for c in concepts:
                    for a in c.meta.get("aliases") or []:
                        a = str(a).removesuffix(".md").lstrip("./")
                        aliases[a] = c.id
                bundles[bid] = Bundle(
                    id=bid, path=root,
                    team=e.get("team") or _derive_team(bid, cmap),
                    description=e.get("description") or _derive_description(cmap),
                    kind=bid.split("/", 1)[0],
                    concepts=cmap, aliases=aliases,
                    freshness=bundle_freshness(root, concepts), warnings=warnings,
                )
            rows = [fts_row(c.uid, b.id, c.title, c.meta, c.body) for b in bundles.values() for c in b.concepts.values()]
            self.bundles, self.errors, self.db = bundles, errors, build_fts(rows)
            self.version = getattr(self, "version", 0) + 1   # Stand für abgeleitete Indizes (persona_index)

    # -- Zugriff auf Konzepte
    def get(self, uid_or_bundle: str, concept_id: str | None = None) -> Concept | None:
        """Konzept per 'bundle:id' oder (bundle, id) holen; Aliase werden aufgelöst."""
        if concept_id is None:
            if ":" not in uid_or_bundle:
                return None
            bid, cid = uid_or_bundle.split(":", 1)
        else:
            bid, cid = uid_or_bundle, concept_id
        b = self.bundles.get(bid)
        if not b:
            return None
        cid = cid.strip().removesuffix(".md").lstrip("/")
        cid = b.aliases.get(cid, cid)
        return b.concepts.get(cid)

    def backlinks(self, c: Concept) -> list[str]:
        b = self.bundles[c.bundle]
        return [o.id for o in b.concepts.values() if c.id in o.links]

    # -- Suche
    def search(self, query: str, bundles: list[str] | None = None, limit: int = 200) -> list[dict]:
        """Rohsuche OHNE Zugriffsprüfung – Aufrufer muss filtern (siehe tools.py)."""
        return query_fts(self.db, self._lock, query, bundles, limit)


_platform: Platform | None = None


def get_platform() -> Platform:
    global _platform
    if _platform is None:
        _platform = Platform()
    else:
        _platform.reload_if_changed()
    return _platform
