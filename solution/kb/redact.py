"""Schwärzen: ein freigegebenes Konzept darf nichts über gesperrte Konzepte verraten.

Problem in den Daten: Auch interne Konzepte verweisen auf vertrauliche Quellen
(z. B. Interviews), und deren Titel, Pfade und Fußnoten-IDs enthalten Personennamen.
Darum wird vor der Ausgabe alles ersetzt, was auf ein für die Persona gesperrtes Konzept
zeigt: Link-Texte, `sources` im Frontmatter, Fußnoten-IDs und -Texte sowie die Titel
gesperrter Konzepte (bei Personen-Konzepten ist der Titel der Name).
Generisch: nutzt nur access.can_read, keine Namen oder Pfade im Code.
"""
from __future__ import annotations

import re

from . import access
from .okf import LINK_RE, Concept, resolve_link

HIDDEN = "[nicht freigegeben]"
_cache: dict = {}


def _hidden(platform, persona: str | None, bundle_id: str) -> dict:
    """Gesperrte Konzepte eines Bundles für eine Persona (gecacht je Policy-Stand)."""
    # Stand der Bundles gehört dazu: nach einer Bearbeitung (z. B. neue Stufe) neu berechnen
    key = (id(platform), getattr(platform, "version", 0), persona, bundle_id, access._cache.get("mtime"))
    if key in _cache:
        return _cache[key]
    b = platform.bundles[bundle_id]
    ids = {c.id for c in b.concepts.values() if not access.can_read(persona, c)[0]}
    titles = set()
    sources: dict[str, str] = {}
    for c in b.concepts.values():
        if c.id in ids and len(c.title) >= 6:
            titles.add(c.title)
        for s in c.meta.get("sources") or []:
            target = _source_target(b, s)
            if target is None or target in ids:
                sources.setdefault(str(s.get("id")), f"q{len(sources) + 1}")
                if s.get("title"):
                    titles.add(str(s["title"]))
    info = {"ids": ids, "titles": sorted(titles, key=len, reverse=True), "sources": sources}
    _cache.clear() if len(_cache) > 64 else None
    _cache[key] = info
    return info


def _source_target(bundle, src: dict) -> str | None:
    res = str(src.get("resource") or "").strip().lstrip("/").removesuffix(".md")
    if not res:
        return None
    res = bundle.aliases.get(res, res)
    return res if res in bundle.concepts else None


def scrub(text: str, info: dict) -> str:
    """Freitext (Snippet, Beschreibung) säubern: gesperrte Quellen-IDs und Titel ersetzen."""
    if not text or not (info["ids"] or info["sources"]):
        return text
    for sid, alias in info["sources"].items():
        text = text.replace(sid, alias)
    for t in info["titles"]:
        if t in text:
            text = text.replace(t, HIDDEN)
    return text


def concept(platform, persona: str | None, c: Concept) -> tuple[dict, str]:
    """(meta, body) eines freigegebenen Konzepts ohne Spuren gesperrter Konzepte."""
    info = _hidden(platform, persona, c.bundle)
    if not (info["ids"] or info["sources"]):
        return dict(c.meta), c.body
    b = platform.bundles[c.bundle]

    def link(m: re.Match) -> str:
        target = resolve_link(c.id, m.group(2))
        target = b.aliases.get(target, target) if target else None
        return HIDDEN if target in info["ids"] else m.group(0)

    body = LINK_RE.sub(link, c.body)
    # Fußnoten-Definitionen gesperrter Quellen: Text komplett ersetzen
    for sid in info["sources"]:
        body = re.sub(rf"^\[\^{re.escape(sid)}\]:.*$", f"[^{sid}]: Quelle {HIDDEN}", body, flags=re.M)
    body = scrub(body, info)

    meta = dict(c.meta)
    if meta.get("sources"):
        meta["sources"] = [s if str(s.get("id")) not in info["sources"]
                           else {"id": info["sources"][str(s.get("id"))], "title": HIDDEN}
                           for s in meta["sources"]]
    for k in ("description", "title"):
        if isinstance(meta.get(k), str):
            meta[k] = scrub(meta[k], info)
    return meta, body


def snippet(query: str, meta: dict, body: str, width: int = 140) -> str | None:
    """Snippet aus dem GESCHWÄRZTEN Text. None, wenn kein Suchwort mehr vorkommt –
    dann traf die Suche nur Geschwärztes, und der Treffer wird nicht gezeigt."""
    # Wortstamm grob nachbilden (Suche nutzt Porter-Stemming: "risks" findet "risk")
    terms = [w.lower() if len(w) <= 4 else w.lower()[:max(4, len(w) - 3)]
             for w in re.findall(r"\w+", query) if len(w) > 1]
    head = " ".join(str(meta.get(k, "")) for k in ("title", "description", "tags", "type")).lower()
    flat = re.sub(r"\s+", " ", body)
    low = flat.lower()
    pos = [low.find(t) for t in terms if t in low]
    if not pos and not any(t in head for t in terms):
        return None
    start = max(0, min(pos) - width // 2) if pos else 0
    if start:
        start = flat.find(" ", start) + 1 or start   # an Wortgrenze beginnen
    return ("… " if start else "") + flat[start:start + width * 2].strip()
