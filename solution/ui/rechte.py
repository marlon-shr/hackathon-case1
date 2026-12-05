"""„Was darf ich sehen?“ – die Zugriffsregel für die aktive Persona, direkt aus policy.yaml.

Zeigt je Bundle die erlaubten Stufen, die Begründung und wie viele Konzepte gesperrt sind,
aufgeteilt nach Grund. Gesperrte Inhalte werden nur gezählt, nie mit Titel oder Pfad genannt.
Kein Logeintrag: Es wird nur gezählt, kein Inhalt herausgegeben (wie der Katalog).
"""
from __future__ import annotations

from kb import access

LEVEL_DE = {"public": "öffentlich", "internal": "intern", "confidential": "vertraulich"}


def summary(platform, persona: str | None) -> list[dict]:
    """Je Bundle: {id, kind, levels, reason, total, visible, blocked: {grund: anzahl}}."""
    rows = []
    for b in platform.bundles.values():
        levels, reason = access.allowed_levels(persona, b.id)
        blocked: dict[str, int] = {}
        visible = 0
        for c in b.concepts.values():
            ok, why = access.can_read(persona, c)
            if ok:
                visible += 1
                continue
            if "ausgenommen" in why:
                key = "Personen- und Kontaktdaten"
            else:
                key = LEVEL_DE.get(c.sensitivity, "ohne Stufe")
            blocked[key] = blocked.get(key, 0) + 1
        rows.append({"id": b.id, "kind": b.kind, "levels": levels, "reason": reason,
                     "total": b.size, "visible": visible, "blocked": blocked})
    return sorted(rows, key=lambda r: (r["kind"] != "account", r["id"]))


def render(platform, persona: str | None, persona_info: dict) -> None:
    import streamlit as st

    try:
        rows = summary(platform, persona)
    except Exception as exc:  # Anzeige darf die Seite nie mitreißen
        st.error(f"Die Zugriffsregel konnte nicht gelesen werden: {exc}")
        return
    total = sum(r["total"] for r in rows)
    visible = sum(r["visible"] for r in rows)
    teams = ", ".join(persona_info.get("teams") or []) or "kein Team"
    st.markdown(f"**{persona_info.get('name', persona)}** · {persona_info.get('role', '')}  \n"
                f"<span class='kb-meta'>Team laut Policy: {teams}</span>", unsafe_allow_html=True)
    c1, c2 = st.columns(2)
    c1.markdown(f"<div class='kb-num'>{visible}</div><div class='kb-label'>Konzepte sichtbar</div>",
                unsafe_allow_html=True)
    c2.markdown(f"<div class='kb-num'>{total - visible}</div><div class='kb-label'>gesperrt</div>",
                unsafe_allow_html=True)
    st.dataframe([{
        "Bundle": r["id"],
        "Erlaubt": " · ".join(LEVEL_DE[lv] for lv in r["levels"]) or "nichts",
        "Sichtbar": f"{r['visible']} / {r['total']}",
        "Gesperrt": ", ".join(f"{n} {k}" for k, n in sorted(r["blocked"].items(), key=lambda x: -x[1])) or "–",
        "Warum": r["reason"],
    } for r in rows], hide_index=True, width="stretch")
    st.markdown(
        "<div class='kb-meta'>Gesperrtes gibt es für dich und deinen Agenten nicht: Suche, Listen, Links und "
        "Öffnen antworten mit „nicht gefunden“. Verweise darauf (Titel, Quellen, Fußnoten) werden geschwärzt. "
        "Die Persona kommt nur aus dieser Oberfläche, der Agent kann sie nicht ändern. "
        "Regeln stehen in <code>solution/policy.yaml</code>, eine Änderung gilt ohne Neustart.</div>",
        unsafe_allow_html=True)
