"""Proposal Intelligence – Oberfläche (Streamlit), eine Seite, drei Spalten.

Quellen | Chat | Studio (Prinzip wie NotebookLM, eigenes Design).
Zugriff auf Bundles nur über die Schnittstelle core/api.py (gefiltert).
Start: streamlit run app.py  (im Ordner solution/)
"""
from __future__ import annotations

import datetime as dt
import re
from pathlib import Path

import streamlit as st

from ui.session import PolicyError, load_personas, new_session_id, write_session

st.set_page_config(page_title="Proposal Intelligence", layout="wide", initial_sidebar_state="collapsed")

# ---------------------------------------------------------------- Schnittstelle
API_NOTE = ""
try:
    from core import api  # Jonas echte Schicht
except ModuleNotFoundError:
    from core import api_stub as api
    API_NOTE = "Attrappe aktiv: Die echte Schnittstelle (core/api.py) fehlt noch."
except Exception as exc:  # echtes Modul vorhanden, aber fehlerhaft
    from core import api_stub as api
    API_NOTE = f"Schnittstelle konnte nicht geladen werden, Attrappe aktiv ({type(exc).__name__}: {exc})."


def call(fn, *args, default=None, **kwargs):
    """Ruft die Schnittstelle auf und meldet Fehler verständlich statt mit Traceback."""
    try:
        return fn(*args, **kwargs)
    except Exception as exc:
        st.error(f"Das hat nicht geklappt: {fn.__name__} ist fehlgeschlagen.")
        st.caption(f"{type(exc).__name__}: {exc}")
        return default


def is_error(result) -> bool:
    return not isinstance(result, dict) or "error" in result or "fehler" in result


# ---------------------------------------------------------------- Stil
css = Path(__file__).with_name("ui").joinpath("style.css")
if css.exists():
    st.markdown(f"<style>{css.read_text(encoding='utf-8')}</style>", unsafe_allow_html=True)


# ---------------------------------------------------------------- Sitzung
def save_session() -> None:
    try:
        write_session(st.session_state.session)
    except Exception as exc:  # Demo darf nie abstürzen
        st.error(f"Sitzung konnte nicht gespeichert werden, OpenCode sieht die Auswahl nicht: {exc}")


def start_session(persona_id: str | None) -> None:
    """Neue Sitzung: neue session_id, keine Bundles, leerer Chat."""
    st.session_state.session = {"session_id": new_session_id(), "persona": persona_id, "bundles": []}
    st.session_state.chat = []
    save_session()


if "session" not in st.session_state:
    start_session(None)  # überschreibt eine alte session.json: nichts bleibt aus früheren Läufen offen

session = st.session_state.session


def on_persona_change() -> None:
    start_session(st.session_state.persona_pick)


def toggle_bundle(bid: str) -> None:
    chosen = set(session["bundles"])
    if st.session_state.get(f"chk_{session['session_id']}_{bid}"):
        chosen.add(bid)
    else:
        chosen.discard(bid)
    session["bundles"] = sorted(chosen)
    save_session()


def add_bundle(bid: str) -> None:
    st.session_state[f"chk_{session['session_id']}_{bid}"] = True
    toggle_bundle(bid)


def fmt_date(value: str) -> str:
    try:
        return dt.date.fromisoformat(str(value)[:10]).strftime("%d.%m.%Y")
    except ValueError:
        return "unbekannt"


# ---------------------------------------------------------------- Nebenansicht
LINK_RE = re.compile(r"\[([^\]]+)\]\([^)]*\)")


def push_view(bundle: str, cid: str) -> None:
    st.session_state.viewer.append((bundle, cid))


def pop_view() -> None:
    if len(st.session_state.viewer) > 1:
        st.session_state.viewer.pop()


@st.dialog("Konzept", width="large", position="right")
def concept_view() -> None:
    stack = st.session_state.get("viewer") or []
    if not stack:
        st.markdown('<div class="pi-empty">Kein Konzept ausgewählt.</div>', unsafe_allow_html=True)
        return
    bundle, cid = stack[-1]
    doc = call(api.open_concept, session, bundle, cid, default={"error": "Fehler"})
    if len(stack) > 1:
        st.button("Zurück", on_click=pop_view, key=f"back_{len(stack)}")
    if is_error(doc):
        st.warning("Dieses Konzept ist nicht verfügbar.")
        st.caption(f"{bundle} / {cid}")
        return
    fm = doc.get("frontmatter") or {}
    st.markdown(f"### {fm.get('title', doc['id'])}")
    st.caption(f"{doc['bundle']} / {doc['id']}")
    pills = []
    for key, label in (("type", "Typ"), ("sensitivity", "Sensitivität"), ("maturity", "Reifegrad"),
                       ("status", "Artikelstatus"), ("owner", "Owner")):
        if fm.get(key) not in (None, ""):
            pills.append(f'<span class="pi-pill">{label}: {fm[key]}</span>')
    stale = fm.get("stale_after")
    if stale and str(stale)[:10] < dt.date.today().isoformat():
        pills.append(f'<span class="pi-pill warn">Veraltet seit {fmt_date(stale)}</span>')
    elif stale:
        pills.append(f'<span class="pi-pill">Gültig bis {fmt_date(stale)}</span>')
    if pills:
        st.markdown("".join(pills), unsafe_allow_html=True)
    if fm.get("description"):
        st.markdown(f"*{fm['description']}*")
    # Relative Links funktionieren im Browser nicht → als Text zeigen, unten folgen
    st.markdown(LINK_RE.sub(r"\1", doc.get("body") or ""))
    links = doc.get("links") or []
    if links:
        st.markdown('<p class="pi-col-title">Verknüpfte Konzepte</p>', unsafe_allow_html=True)
        for i, link in enumerate(links):
            st.button(link.get("title") or link["id"], key=f"lnk_{len(stack)}_{i}",
                      on_click=push_view, args=(link["bundle"], link["id"]), width="stretch")


def open_concept(bundle: str, cid: str) -> None:
    st.session_state.viewer = [(bundle, cid)]
    concept_view()


# ---------------------------------------------------------------- Kopfzeile
try:
    personas = load_personas()
    policy_error = ""
except PolicyError as exc:
    personas, policy_error = [], str(exc)
by_id = {p["id"]: p for p in personas}

head_l, head_r = st.columns([3, 2], vertical_alignment="center")
with head_l:
    st.markdown('<p class="pi-brand">Proposal Intelligence</p>'
                '<span class="pi-sub">Von der Ausschreibung zum belegten Angebot</span>',
                unsafe_allow_html=True)
with head_r:
    if personas:
        current = session.get("persona")
        st.selectbox(
            "Persona", options=[p["id"] for p in personas], key="persona_pick",
            index=list(by_id).index(current) if current in by_id else None,
            placeholder="Persona wählen", label_visibility="collapsed",
            format_func=lambda pid: f"{by_id[pid]['name']} · {by_id[pid]['team'] or 'ohne Team'}",
            on_change=on_persona_change,
        )
        me = by_id.get(session.get("persona"))
        if me:
            role = f" ({me['role']})" if me["role"] else ""
            st.markdown(f'<div class="pi-who">Angemeldet als: <b>{me["name"]}</b> · '
                        f'{me["team"] or "ohne Team"}{role}</div>', unsafe_allow_html=True)
    else:
        st.warning(f"{policy_error} Bitte config/policy.yaml anlegen.")

if API_NOTE:
    st.caption(API_NOTE)

if not session.get("persona"):
    st.markdown('<div class="pi-empty">Wähle oben rechts eine Persona. Danach siehst du die Bundles, '
                'die diese Persona nutzen darf.</div>', unsafe_allow_html=True)
    st.stop()

# ---------------------------------------------------------------- Drei Spalten
col_src, col_chat, col_studio = st.columns([1.15, 1.6, 1], gap="large")

with col_src:
    st.markdown('<p class="pi-col-title">Quellen</p>', unsafe_allow_html=True)
    query = st.text_input("Thema suchen", placeholder="Thema oder Frage, z. B. aus der Ausschreibung",
                          label_visibility="collapsed")
    bundles = call(api.list_bundles, session, default=[]) or []
    known = {b["id"]: b for b in bundles}

    if query.strip():
        with st.spinner("Suche passende Bundles …"):
            suggestions = call(api.suggest_bundles, session, query, k=3, default=[]) or []
        if suggestions:
            st.caption("Vorschläge")
            for s in suggestions:
                with st.container(border=True):
                    st.markdown(f"**{known.get(s['id'], {}).get('title') or s['id']}**")
                    if s.get("why"):
                        st.caption(f"Passend: {s['why']}")
                    if s["id"] in session["bundles"]:
                        st.caption("Bereits verbunden")
                    else:
                        st.button("Verbinden", key=f"add_{s['id']}", on_click=add_bundle, args=(s["id"],))
        else:
            st.markdown('<div class="pi-empty">Kein Bundle passt zu diesem Thema.</div>',
                        unsafe_allow_html=True)

        if session["bundles"]:
            hits = call(api.search, session, query, k=6, default=[]) or []
            if hits:
                st.caption("Treffer in verbundenen Bundles")
                for h in hits:
                    if st.button(h.get("title") or h["id"], key=f"hit_{h['bundle']}_{h['id']}",
                                 help=h.get("snippet"), width="stretch"):
                        open_concept(h["bundle"], h["id"])

    st.caption(f"Alle Bundles · {len(session['bundles'])} von {len(bundles)} verbunden")
    if not bundles:
        st.markdown('<div class="pi-empty">Noch keine Bundles registriert.</div>', unsafe_allow_html=True)
    groups: dict[str, list] = {}
    for b in bundles:
        groups.setdefault(b["id"].split("/")[0], []).append(b)
    for group, items in groups.items():
        st.markdown(f'<p class="pi-col-title">{group.capitalize()}</p>', unsafe_allow_html=True)
        for b in items:
            with st.container(border=True):
                key = f"chk_{session['session_id']}_{b['id']}"
                if key not in st.session_state:
                    st.session_state[key] = b["id"] in session["bundles"]
                st.checkbox(f"**{b.get('title') or b['id']}**", key=key,
                            on_change=toggle_bundle, args=(b["id"],))
                st.markdown(f'<div class="pi-empty" style="padding:0">'
                            f'{b.get("description") or "Keine Beschreibung hinterlegt."}</div>',
                            unsafe_allow_html=True)
                st.markdown(f'<div class="pi-meta">{b.get("team") or "Team unbekannt"} · '
                            f'{b.get("concepts", 0)} Konzepte · Stand {fmt_date(b.get("updated", ""))}</div>',
                            unsafe_allow_html=True)

with col_chat:
    st.markdown('<p class="pi-col-title">Chat</p>', unsafe_allow_html=True)
    if session["bundles"]:
        st.markdown(f'<div class="pi-empty">OpenCode nutzt jetzt {len(session["bundles"])} Bundle(s): '
                    f'{", ".join(session["bundles"])}.<br>Der Chat in der Oberfläche folgt. Bis dahin '
                    f'direkt in OpenCode fragen, die Auswahl gilt sofort.</div>', unsafe_allow_html=True)
    else:
        st.markdown('<div class="pi-empty">Verbinde links mindestens ein Bundle. Dann kannst du Fragen '
                    'stellen oder eine Ausschreibung einfügen.</div>', unsafe_allow_html=True)
    st.chat_input("Frage stellen (folgt in Runde 2)", disabled=True)

with col_studio:
    st.markdown('<p class="pi-col-title">Studio</p>', unsafe_allow_html=True)
    for label in ("Angebotspräsentation", "Interne Bid Note", "Quellenkarte",
                  "Anforderungs-Check", "Zugriffslog"):
        st.button(label, key=f"studio_{label}", disabled=True, width="stretch")
    st.markdown('<div class="pi-empty">Ergebnisse erscheinen hier, sobald das Studio angebunden ist.</div>',
                unsafe_allow_html=True)
