"""Die Werkzeuge, die der Agent (über MCP) und die Oberfläche nutzen.

Einzige Stelle, an der Bundle-Inhalte herausgegeben werden. Jeder Aufruf:
  1. liest die aktuelle Session (Persona + verbundene Bundles) neu,
  2. lässt nur verbundene Bundles zu (Auswahl begrenzt den Agenten wirklich),
  3. prüft jede Stufe gegen policy.yaml und protokolliert die Entscheidung.
Verweigerte Inhalte werden weder mit Titel noch mit Pfad genannt.
"""
from __future__ import annotations

import re

from . import access, persona_index, redact, session
from .okf import Concept
from .registry import expand_query, get_platform

NOT_AVAILABLE = "Nicht gefunden oder kein Zugriff (Policy)."
SNIPPET_MAX = 300


def _ctx():
    return get_platform(), session.load()


def _no_session_hint(s: dict) -> str | None:
    if not s.get("persona"):
        return "Keine Persona aktiv. Bitte im Bundle-Katalog (Oberfläche) anmelden."
    if not s.get("selected"):
        return ("Keine Bundles verbunden. Der Nutzer kann im Katalog Bundles verbinden – "
                "oder auf Wunsch des Nutzers `connect_bundle` aufrufen.")
    return None


def _visible(s: dict, c: Concept, action: str, query: str = "") -> bool:
    ok, reason = access.can_read(s.get("persona"), c)
    access.log(s, action, c.uid, ok, reason, query)
    return ok


def _cite(c: Concept) -> str:
    return f"`{c.uid}`"


# ---------------------------------------------------------------- Katalog

def list_bundles() -> list[dict]:
    """Alle registrierten Bundles mit Metadaten, Verbindungsstatus und Sichtbarkeit für die Persona."""
    p, s = _ctx()
    out = []
    for b in p.bundles.values():
        levels, reason = access.allowed_levels(s.get("persona"), b.id)
        info = b.info()
        info.pop("sensitivity")
        info["visible_concepts"] = sum(1 for c in b.concepts.values() if access.can_read(s.get("persona"), c)[0])
        info["your_access"] = levels
        info["access_reason"] = reason
        info["connected"] = b.id in s.get("selected", [])
        out.append(info)
    return out


DESCRIPTION_BONUS = 10.0
_STOP = {"and", "the", "for", "with", "our", "von", "und", "der", "die", "das", "mit", "für", "ein", "eine"}


def suggest_bundles(topic: str, limit: int = 5) -> list[dict]:
    """Bundles zu einem Thema vorschlagen – zählt nur Inhalte, die die Persona sehen darf."""
    p, s = _ctx()
    scores: dict[str, dict] = {}
    for hit in persona_index.search(p, s.get("persona"), topic, limit=300):
        c = p.get(hit["uid"])
        ok, _ = access.can_read(s.get("persona"), c)
        if not ok:
            continue  # bewusst nicht geloggt: Vorschlag ist kein Inhaltszugriff
        e = scores.setdefault(c.bundle, {"bundle": c.bundle, "score": 0.0, "hits": 0, "examples": [], "_top": []})
        e["_top"].append(hit["score"])
        e["hits"] += 1
        if len(e["examples"]) < 3:
            e["examples"].append(c.title)
    # Wertung: die 3 besten Treffer (sonst gewinnt immer das größte Bundle) plus ein Bonus je Suchwort,
    # das in Beschreibung oder ID des Bundles steht (wer „SAP“ sucht, meint das SAP-Portfolio, auch wenn
    # „SAP“ in fast jedem Bundle vorkommt und in der Volltextsuche deshalb kaum zählt).
    words = {w for w in re.findall(r"\w+", topic.lower()) if len(w) > 2 and w not in _STOP}
    for e in scores.values():
        b = p.bundles[e["bundle"]]
        about = set(re.findall(r"\w+", f"{b.id} {b.description}".lower()))
        e["score"] = sum(sorted(e.pop("_top"), reverse=True)[:3]) + DESCRIPTION_BONUS * len(words & about)
    ranked = sorted(scores.values(), key=lambda e: -e["score"])[:limit]
    for e in ranked:
        e["score"] = round(e["score"], 1)
        e["description"] = p.bundles[e["bundle"]].description
        e["connected"] = e["bundle"] in s.get("selected", [])
    return ranked


# ---------------------------------------------------------------- Agent-Werkzeuge

def search(query: str, bundle: str | None = None, limit: int = 8) -> str:
    p, s = _ctx()
    if hint := _no_session_hint(s):
        return hint
    selected = s["selected"]
    if bundle:
        if bundle not in selected:
            return f"Bundle `{bundle}` ist nicht verbunden. Verbunden: {', '.join(selected)}"
        scope = [bundle]
    else:
        scope = selected
    lines, n = [], 0
    for hit in persona_index.search(p, s.get("persona"), query, bundles=scope):
        c = p.get(hit["uid"])
        if not _visible(s, c, "search", query):
            continue
        meta, body = redact.concept(p, s.get("persona"), c)
        sn = redact.snippet(expand_query(query), meta, body)   # dieselben Begriffe wie die Suche
        if sn is None:
            continue  # Treffer nur im geschwärzten Teil -> zählt nicht (kein Seitenkanal)
        n += 1
        desc = meta.get("description", "")
        lines.append(f"{n}. **{c.title}** {_cite(c)} · {c.meta.get('type', '')} · {c.sensitivity}\n"
                     f"   {desc}\n   {sn[:SNIPPET_MAX]}")
        if n >= limit:
            break
    if not lines:
        return f"Keine Treffer für „{query}“ in: {', '.join(scope)}."
    return f"Treffer für „{query}“ (durchsucht: {', '.join(scope)}):\n\n" + "\n".join(lines)


def _resolve(p, s, concept_id: str, bundle: str | None) -> Concept | None:
    """'bundle:id' oder id + bundle; ohne Bundle: in allen verbundenen suchen."""
    concept_id = concept_id.strip().strip("`")
    if ":" in concept_id:
        b, cid = concept_id.split(":", 1)
        return p.get(b, cid) if b in s["selected"] else None
    for b in ([bundle] if bundle else s["selected"]):
        if b in s["selected"] and (c := p.get(b, concept_id)):
            return c
    return None


def open_concept(concept_id: str, bundle: str | None = None) -> str:
    p, s = _ctx()
    if hint := _no_session_hint(s):
        return hint
    c = _resolve(p, s, concept_id, bundle)
    if not c:
        access.log(s, "open", concept_id, False, "nicht gefunden / nicht verbunden")
        return NOT_AVAILABLE
    if not _visible(s, c, "open"):
        return NOT_AVAILABLE
    meta, body = redact.concept(p, s.get("persona"), c)
    meta.pop("generated", None)
    head = "\n".join(f"- **{k}**: {v}" for k, v in meta.items())
    return f"# {c.title}\nQuelle: {_cite(c)}\n\n{head}\n\n---\n{body.strip()}"


def follow_links(concept_id: str, bundle: str | None = None) -> str:
    p, s = _ctx()
    if hint := _no_session_hint(s):
        return hint
    c = _resolve(p, s, concept_id, bundle)
    if not c or not _visible(s, c, "links"):
        return NOT_AVAILABLE

    def fmt(ids: list[str]) -> list[str]:
        out = []
        for cid in ids:
            t = p.get(c.bundle, cid)
            if t and _visible(s, t, "links"):
                desc = redact.scrub(str(t.meta.get("description", "")), redact._hidden(p, s.get("persona"), t.bundle))
                out.append(f"- **{t.title}** {_cite(t)} – {desc}")
        return out

    outgoing, back = fmt(c.links), fmt(p.backlinks(c))
    return (f"Links von **{c.title}** {_cite(c)}\n\n### Verweist auf\n" + ("\n".join(outgoing) or "–")
            + "\n\n### Wird verlinkt von\n" + ("\n".join(back) or "–"))


def list_concepts(bundle: str, folder: str = "") -> str:
    """Inhaltsverzeichnis eines verbundenen Bundles – nur sichtbare Konzepte."""
    p, s = _ctx()
    if hint := _no_session_hint(s):
        return hint
    if bundle not in s["selected"] or bundle not in p.bundles:
        return f"Bundle `{bundle}` ist nicht verbunden. Verbunden: {', '.join(s['selected'])}"
    folder = folder.strip("/")
    levels, _ = access.allowed_levels(s.get("persona"), bundle)
    groups: dict[str, list[str]] = {}
    for c in sorted(p.bundles[bundle].concepts.values(), key=lambda c: c.id):
        if folder and not c.id.startswith(folder + "/"):
            continue
        if not access.can_read(s.get("persona"), c)[0]:
            continue  # nicht gelistet, nicht einzeln geloggt (sonst Log-Flut)
        groups.setdefault(c.id.rsplit("/", 1)[0] if "/" in c.id else ".", []).append(
            f"- {c.title} `{c.uid}` – {redact.scrub(str(c.meta.get('description', '')), redact._hidden(p, s.get('persona'), bundle))}")
    if not groups:
        return f"Keine sichtbaren Konzepte in `{bundle}`{'/' + folder if folder else ''}."
    access.log(s, "list", f"{bundle}/{folder}", True, f"gelistet mit Stufen {levels}")
    return "\n\n".join(f"## {g}\n" + "\n".join(items) for g, items in groups.items())


def connect_bundle(bundle: str) -> str:
    p, s = _ctx()
    if bundle not in p.bundles:
        return f"Unbekanntes Bundle `{bundle}`. Registriert: {', '.join(p.bundles)}"
    new = session.connect(bundle)
    return f"`{bundle}` verbunden. Aktiv: {', '.join(new['selected'])}"


def disconnect_bundle(bundle: str) -> str:
    new = session.disconnect(bundle)
    return f"`{bundle}` getrennt. Aktiv: {', '.join(new['selected']) or '–'}"
