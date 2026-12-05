"""Suchindex je Persona: nur sichtbare Konzepte, nur in geschwärzter Fassung.

Warum: Der gemeinsame Index enthält auch gesperrte Konzepte und ungeschwärzten Text.
Selbst wenn jeder Treffer danach gefiltert wird, beeinflusst gesperrter Text sonst die
Rangfolge (z. B. „<Name> run“ hebt Konzepte, die im geschwärzten Teil auf die Person verweisen).
Hier sieht die Suche nur, was die Persona auch lesen darf – kein Seitenkanal über Treffer,
Rangfolge oder Anzahl.

Neu gebaut, sobald sich Registry, Policy oder die Persona ändern (Bau < 0,1 s).
"""
from __future__ import annotations

import threading

from . import access, redact
from .registry import Platform, build_fts, fts_row, query_fts

_lock = threading.Lock()
_cache: dict = {}


def _build(p: Platform, persona: str | None):
    rows = []
    for b in p.bundles.values():
        for c in b.concepts.values():
            if not access.can_read(persona, c)[0]:
                continue
            meta, body = redact.concept(p, persona, c)
            rows.append(fts_row(c.uid, b.id, str(meta.get("title") or c.title), meta, body))
    return build_fts(rows)


def search(p: Platform, persona: str | None, query: str, bundles: list[str] | None = None,
           limit: int = 200) -> list[dict]:
    """Wie Platform.search, aber nur über das, was die Persona sehen darf (geschwärzt)."""
    access.policy()   # Policy-Stand aktualisieren (mtime im Cache)
    key = (id(p), getattr(p, "version", 0), persona, access._cache.get("mtime"))
    with _lock:
        db = _cache.get(key)
        if db is None:
            if len(_cache) > 16:
                _cache.clear()
            db = _cache[key] = _build(p, persona)
    return query_fts(db, _lock, query, bundles, limit)
