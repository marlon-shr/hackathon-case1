"""OKF-0.2-Bundles einlesen: Frontmatter, Text, Links, Aliase.

Ein Konzept = eine .md-Datei. ID = Pfad im Bundle ohne .md.
index.md und log.md sind reservierte OKF-Dateien und KEINE Konzepte.
"""
from __future__ import annotations

import posixpath
import re
from dataclasses import dataclass, field
from pathlib import Path

import yaml

RESERVED = {"index.md", "log.md"}
LINK_RE = re.compile(r"\[([^\]]*)\]\(([^)\s]+)\)")
FRONTMATTER_RE = re.compile(r"\A---\s*\n(.*?)\n---\s*\n?", re.S)
SENSITIVITY_LEVELS = ("public", "internal", "confidential")


@dataclass
class Concept:
    bundle: str              # z. B. "portfolio/sap"
    id: str                  # z. B. "items/rise-path"
    meta: dict
    body: str
    links: list[str] = field(default_factory=list)   # aufgelöste Konzept-IDs im selben Bundle

    @property
    def uid(self) -> str:
        return f"{self.bundle}:{self.id}"

    @property
    def title(self) -> str:
        return str(self.meta.get("title") or self.id)

    @property
    def sensitivity(self) -> str:
        s = str(self.meta.get("sensitivity", "")).strip().lower()
        # Fehlender/unbekannter Wert -> wie vertraulich behandeln (sicherer Default)
        return s if s in SENSITIVITY_LEVELS else "confidential"


def parse_file(path: Path) -> tuple[dict, str, list[str]]:
    text = path.read_text(encoding="utf-8", errors="replace")
    meta: dict = {}
    m = FRONTMATTER_RE.match(text)
    if m:
        try:
            meta = yaml.safe_load(m.group(1)) or {}
            if not isinstance(meta, dict):
                meta = {}
        except yaml.YAMLError:
            meta = {"_frontmatter_error": True}
        text = text[m.end():]
    return meta, text, warnings_for(meta)


def warnings_for(meta: dict) -> list[str]:
    w = []
    if meta.get("_frontmatter_error"):
        w.append("Frontmatter nicht lesbar")
    if "sensitivity" not in meta:
        w.append("sensitivity fehlt – als confidential behandelt")
    return w


def resolve_link(concept_id: str, target: str) -> str | None:
    """Relativen Markdown-Link auf eine Konzept-ID im selben Bundle abbilden."""
    if re.match(r"^[a-z]+:", target) or target.startswith("#"):
        return None  # extern (http:, mailto:) oder nur Anker
    target = target.split("#", 1)[0].split("?", 1)[0]
    if not target:
        return None
    base = posixpath.dirname(concept_id)
    p = posixpath.normpath(posixpath.join(base, target))
    if p.startswith(".."):
        return None  # verlässt das Bundle
    if target.endswith("/"):
        return p.rstrip("/") + "/index"   # Ordner-Link -> Ordner-Index (reserviert)
    return p[:-3] if p.endswith(".md") else p


def load_bundle(bundle_id: str, root: Path) -> tuple[list[Concept], list[str]]:
    """Alle Konzepte eines Bundles laden. Gibt (Konzepte, Warnungen) zurück."""
    concepts, warnings = [], []
    for f in sorted(root.rglob("*.md")):
        if f.name in RESERVED:
            continue
        cid = f.relative_to(root).with_suffix("").as_posix()
        meta, body, w = parse_file(f)
        warnings += [f"{bundle_id}:{cid}: {x}" for x in w]
        links = []
        for _, target in LINK_RE.findall(body):
            r = resolve_link(cid, target)
            if r and r not in links and not r.endswith("/index") and r != "index":
                links.append(r)
        concepts.append(Concept(bundle_id, cid, meta, body, links))
    return concepts, warnings


def bundle_freshness(root: Path, concepts: list[Concept]) -> str | None:
    """Neuestes Datum aus log.md, sonst neuestes generated/verified."""
    log = root / "log.md"
    if log.exists():
        dates = re.findall(r"^##\s+(\d{4}-\d{2}-\d{2})", log.read_text(encoding="utf-8"), re.M)
        if dates:
            return max(dates)
    stamps = []
    for c in concepts:
        for key in ("generated", "verified"):
            v = c.meta.get(key)
            if isinstance(v, dict) and v.get("at"):
                stamps.append(str(v["at"])[:10])
    return max(stamps) if stamps else None
