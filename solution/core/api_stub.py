"""Attrappe der Schnittstelle core/api.py (siehe docs/plan.md).

Gleiche Funktionen, gleiche Rückgaben – nur damit die Oberfläche gebaut werden
kann, solange Jonas echte Schicht (Registry, Suche, Zugriffsschutz) fehlt.

Vereinfachungen gegenüber dem echten Modul:
- Bundles werden direkt aus ../bundles erkannt (Ordner mit index.md + okf_version).
  Liegt config/registry.yaml vor, werden Team und Beschreibung von dort gelesen.
- Zugriffsschutz: Vorsichtshalber ist "confidential" für ALLE gesperrt.
- Suche: einfache Wortzählung statt BM25.
"""
from __future__ import annotations

import datetime as _dt
import posixpath
import re
from pathlib import Path

import yaml

_SOLUTION_DIR = Path(__file__).resolve().parent.parent
_BUNDLES_DIR = _SOLUTION_DIR.parent / "bundles"
_REGISTRY = _SOLUTION_DIR / "config" / "registry.yaml"
_RESERVED = {"index.md", "log.md"}
_BLOCKED_SENSITIVITY = {"confidential"}
_NOT_FOUND = {"error": "nicht gefunden"}

_cache: dict | None = None
_logs: dict[str, list] = {}

_LINK_RE = re.compile(r"\[([^\]]+)\]\(([^)\s#]+)(?:#[^)]*)?\)")
_WORD_RE = re.compile(r"[a-z0-9äöüß][a-z0-9äöüß.\-/]*", re.I)


# ---------------------------------------------------------------- Laden
def _split_frontmatter(text: str) -> tuple[dict, str]:
    if text.startswith("---"):
        parts = text.split("\n---", 1)
        if len(parts) == 2:
            try:
                fm = yaml.safe_load(parts[0][3:]) or {}
            except yaml.YAMLError:
                fm = {}
            return (fm if isinstance(fm, dict) else {}), parts[1].lstrip("-\n")
    return {}, text


def _registry_entries() -> dict:
    """Liest config/registry.yaml tolerant (Liste oder Dict), sonst leer."""
    if not _REGISTRY.exists():
        return {}
    try:
        data = yaml.safe_load(_REGISTRY.read_text(encoding="utf-8")) or {}
    except (OSError, yaml.YAMLError):
        return {}
    items = data.get("bundles", data) if isinstance(data, dict) else data
    out = {}
    if isinstance(items, dict):
        items = [dict(v or {}, id=k) for k, v in items.items()]
    for entry in items or []:
        if isinstance(entry, dict) and entry.get("id"):
            out[str(entry["id"])] = entry
    return out


def _load() -> dict:
    global _cache
    if _cache is not None:
        return _cache
    registry = _registry_entries()
    bundles = {}
    if _BUNDLES_DIR.exists():
        for index in sorted(_BUNDLES_DIR.rglob("index.md")):
            root = index.parent
            head = index.read_text(encoding="utf-8", errors="replace")[:200]
            if "okf_version" not in head:
                continue
            bid = root.relative_to(_BUNDLES_DIR).as_posix()
            concepts = {}
            for f in root.rglob("*.md"):
                if f.name in _RESERVED:
                    continue
                fm, body = _split_frontmatter(f.read_text(encoding="utf-8", errors="replace"))
                cid = f.relative_to(root).with_suffix("").as_posix()
                concepts[cid] = {"frontmatter": fm, "body": body}
            reg = registry.get(bid, {})
            bundles[bid] = {
                "id": bid,
                "title": reg.get("title") or bid,
                "description": reg.get("description") or "",
                "team": reg.get("team") or "",
                "concepts": concepts,
            }
    _cache = bundles
    return bundles


# ---------------------------------------------------------------- Filter
def _allowed(session: dict, bundle: str, fm: dict) -> tuple[bool, str]:
    if bundle not in (session.get("bundles") or []):
        return False, "Bundle nicht gewählt"
    if str(fm.get("sensitivity", "")).lower() in _BLOCKED_SENSITIVITY:
        return False, "Attrappe: confidential gesperrt"
    return True, "erlaubt"


def _visible(session: dict, bundle: str, *, only_selected: bool = True):
    b = _load().get(bundle)
    if not b:
        return {}
    probe = session if only_selected else dict(session, bundles=[bundle])
    return {cid: c for cid, c in b["concepts"].items() if _allowed(probe, bundle, c["frontmatter"])[0]}


def _log(session: dict, aktion: str, bundle: str, cid: str, erlaubt: bool, grund: str) -> None:
    _logs.setdefault(session.get("session_id", "?"), []).append({
        "zeit": _dt.datetime.now().isoformat(timespec="seconds"),
        "aktion": aktion, "bundle": bundle, "id": cid, "erlaubt": erlaubt, "grund": grund,
    })


# ---------------------------------------------------------------- Hilfen
def _terms(text: str) -> list[str]:
    return [w.lower() for w in _WORD_RE.findall(text or "") if len(w) > 1]


def _text_of(c: dict) -> str:
    fm = c["frontmatter"]
    tags = " ".join(map(str, fm.get("tags") or []))
    return f'{fm.get("title", "")} {fm.get("description", "")} {tags} {c["body"]}'


def _score(query: str, text: str) -> float:
    words = _terms(query)
    low = text.lower()
    if not words:
        return 0.0
    score = sum(low.count(w) for w in words)
    hits = sum(1 for w in words if w in low)
    if query.strip().lower() in low:
        score += 5
    return score * hits / len(words)


def _snippet(query: str, body: str, width: int = 160) -> str:
    low = body.lower()
    pos = min((p for p in (low.find(w) for w in _terms(query)) if p >= 0), default=0)
    start = max(0, pos - width // 3)
    text = re.sub(r"\s+", " ", body[start:start + width]).strip()
    return ("…" if start else "") + text + "…"


def _updated(concepts: dict) -> str:
    dates = []
    for c in concepts.values():
        gen = c["frontmatter"].get("generated")
        at = gen.get("at") if isinstance(gen, dict) else None
        if at:
            dates.append(str(at)[:10])
    return max(dates) if dates else ""


def _resolve(bundle: str, concept_id: str) -> str | None:
    concepts = _load().get(bundle, {}).get("concepts", {})
    cid = (concept_id or "").strip().strip("/")
    cid = cid[:-3] if cid.endswith(".md") else cid
    if cid in concepts:
        return cid
    for real, c in concepts.items():  # alte Pfade (aliases)
        aliases = [str(a) for a in (c["frontmatter"].get("aliases") or [])]
        folder = posixpath.dirname(real)
        if cid in aliases or any(cid == posixpath.join(folder, a) for a in aliases):
            return real
    return None


def _raw_links(bundle: str, cid: str) -> list[str]:
    c = _load()[bundle]["concepts"][cid]
    out = []
    for _, target in _LINK_RE.findall(c["body"]):
        if "://" in target or not target.endswith(".md"):
            continue
        path = posixpath.normpath(posixpath.join(posixpath.dirname(cid), target))
        if path.startswith(".."):
            continue
        real = _resolve(bundle, path)
        if real and real != cid and real not in out:
            out.append(real)
    return out


# ---------------------------------------------------------------- Schnittstelle
def list_bundles(session: dict) -> list[dict]:
    out = []
    for bid, b in _load().items():
        out.append({
            "id": bid, "title": b["title"], "description": b["description"],
            "team": b["team"], "concepts": len(b["concepts"]), "updated": _updated(b["concepts"]),
        })
    return out


def suggest_bundles(session: dict, text: str, k: int = 3) -> list[dict]:
    if not (text or "").strip():
        return []
    ranked = []
    for bid in _load():
        visible = _visible(session, bid, only_selected=False)
        scored = sorted(((_score(text, _text_of(c)), c) for c in visible.values()),
                        key=lambda x: x[0], reverse=True)
        top = [s for s in scored if s[0] > 0][:3]
        if top:
            why = ", ".join(str(c["frontmatter"].get("title", "")) for _, c in top)
            ranked.append({"id": bid, "score": round(sum(s for s, _ in top), 2), "why": why})
    ranked.sort(key=lambda r: r["score"], reverse=True)
    return ranked[:k]


def search(session: dict, query: str, bundles: list | None = None, k: int = 10) -> list[dict]:
    targets = [b for b in (bundles or session.get("bundles") or []) if b in (session.get("bundles") or [])]
    hits = []
    for bid in targets:
        for cid, c in _visible(session, bid).items():
            s = _score(query, _text_of(c))
            if s > 0:
                hits.append({"bundle": bid, "id": cid, "title": c["frontmatter"].get("title", cid),
                             "snippet": _snippet(query, c["body"]), "score": round(s, 2)})
    hits.sort(key=lambda h: h["score"], reverse=True)
    _log(session, "search", ",".join(targets), query, True, f"{len(hits[:k])} Treffer")
    return hits[:k]


def open_concept(session: dict, bundle: str, concept_id: str) -> dict:
    cid = _resolve(bundle, concept_id) if bundle in _load() else None
    if not cid:
        _log(session, "open", bundle, concept_id, False, "nicht vorhanden")
        return dict(_NOT_FOUND)
    c = _load()[bundle]["concepts"][cid]
    ok, grund = _allowed(session, bundle, c["frontmatter"])
    _log(session, "open", bundle, cid, ok, grund)
    if not ok:
        return dict(_NOT_FOUND)
    return {"bundle": bundle, "id": cid, "frontmatter": c["frontmatter"], "body": c["body"],
            "links": get_links(session, bundle, cid, _log_it=False)}


def get_links(session: dict, bundle: str, concept_id: str, _log_it: bool = True) -> list[dict]:
    cid = _resolve(bundle, concept_id) if bundle in _load() else None
    if not cid or not _allowed(session, bundle, _load()[bundle]["concepts"][cid]["frontmatter"])[0]:
        return []
    visible = _visible(session, bundle)
    out = [{"bundle": bundle, "id": t, "title": visible[t]["frontmatter"].get("title", t)}
           for t in _raw_links(bundle, cid) if t in visible]
    if _log_it:
        _log(session, "links", bundle, cid, True, f"{len(out)} Links")
    return out


def get_log(session: dict) -> list[dict]:
    return list(_logs.get(session.get("session_id", "?"), []))
