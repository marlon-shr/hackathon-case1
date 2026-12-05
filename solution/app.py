"""Bundle-Katalog: Bundles finden, verstehen und mit dem eigenen Agenten verbinden.

Start:  streamlit run solution/app.py
Die Auswahl landet in .state/session.json und wirkt beim nächsten Werkzeugaufruf
des OpenCode-Agenten – ohne CLI, Config oder Neustart.
"""
from __future__ import annotations

import json
import sys
from datetime import datetime
from pathlib import Path

import streamlit as st

sys.path.insert(0, str(Path(__file__).parent))
from kb import access, session, tools  # noqa: E402
from kb.registry import SOLUTION_DIR, get_platform  # noqa: E402

st.set_page_config(page_title="3C Knowledge Bundles", layout="wide")
st.markdown(f"<style>{(SOLUTION_DIR / 'ui' / 'style.css').read_text()}</style>", unsafe_allow_html=True)

KIND_LABEL = {"account": "Kunde", "portfolio": "Portfolio"}


def bundle_title(bid: str) -> str:
    kind, name = bid.split("/", 1)
    return f"{name.replace('-', ' ').title()}"


# ---------------------------------------------------------------- Plattform + Session laden
try:
    platform = get_platform()
except Exception as e:  # Demo darf nie mit Traceback enden
    st.error(f"Die Bundles konnten nicht geladen werden: {e}")
    st.stop()

personas = access.personas()
sess = session.load()

# ---------------------------------------------------------------- Seitenleiste: wer bin ich, was ist verbunden
with st.sidebar:
    st.markdown("### Angemeldet als")
    ids = list(personas)
    current = sess.get("persona") if sess.get("persona") in personas else None
    choice = st.selectbox(
        "Persona", ids, index=ids.index(current) if current else None,
        format_func=lambda p: f"{personas[p]['name']} – {personas[p]['role']}",
        placeholder="Persona wählen", label_visibility="collapsed",
    )
    if choice and choice != current:
        sess = session.start(choice)
        st.toast(f"Neue Sitzung für {personas[choice]['name']} gestartet.")
        st.rerun()

    st.markdown("### Mit deinem Agenten verbunden")
    if not sess.get("selected"):
        st.caption("Noch nichts verbunden. Wähle rechts ein Bundle aus.")
    for bid in sess.get("selected", []):
        c1, c2 = st.columns([4, 1])
        c1.markdown(f"**{bundle_title(bid)}**  \n<span class='kb-meta'>{bid}</span>", unsafe_allow_html=True)
        if c2.button("✕", key=f"rm-{bid}", help="Trennen"):
            session.disconnect(bid)
            st.rerun()
    if sess.get("session_id"):
        st.caption(f"Sitzung {sess['session_id']} · Änderungen gelten sofort für die nächste Agenten-Antwort.")

if not sess.get("persona"):
    st.title("Wissen für dein nächstes Angebot")
    st.markdown("<p class='kb-sub'>Wähle links, wer du bist. Danach siehst du, welche Bundles du nutzen darfst.</p>",
                unsafe_allow_html=True)
    st.stop()

persona = personas[sess["persona"]]

# ---------------------------------------------------------------- Kopf
st.title("Wissen für dein nächstes Angebot")
st.markdown(f"<p class='kb-sub'>Hallo {persona['name'].split()[0]}. Sag, worum es geht – wir schlagen die passenden "
            f"Bundles vor. Ein Klick verbindet sie mit deinem Agenten.</p>", unsafe_allow_html=True)

tab_find, tab_preview, tab_log, tab_agent = st.tabs(["Bundles finden", "Vorschau", "Zugriffsprotokoll", "Agent"])

# ---------------------------------------------------------------- Tab 1: finden + verbinden
with tab_find:
    topic = st.text_input("Worum geht es?", placeholder="z. B. S/4HANA-Migration mit festem Preis und 24/7-Betrieb",
                          label_visibility="collapsed")
    if topic.strip():
        sugg = tools.suggest_bundles(topic)
        if not sugg:
            st.info("Dazu haben wir in den für dich sichtbaren Bundles nichts gefunden. Versuch andere Begriffe.")
        else:
            st.markdown("#### Passt zu deinem Thema")
            open_ids = [s["bundle"] for s in sugg if not s["connected"]]
            if open_ids and st.button(f"Alle {len(open_ids)} vorgeschlagenen verbinden", type="primary"):
                session.set_selected(sess["selected"] + open_ids)
                st.rerun()
            top = sugg[0]["score"] or 1
            for s in sugg:
                with st.container(border=True):
                    c1, c2 = st.columns([5, 1])
                    c1.markdown(f"**{bundle_title(s['bundle'])}** <span class='kb-pill muted'>"
                                f"{KIND_LABEL.get(s['bundle'].split('/')[0], '')}</span>"
                                f"<span class='kb-meta'>{s['hits']} passende Inhalte</span>", unsafe_allow_html=True)
                    c1.progress(min(1.0, s["score"] / top))
                    c1.caption("z. B. " + " · ".join(s["examples"]))
                    if s["connected"]:
                        c2.markdown("<span class='kb-pill'>verbunden</span>", unsafe_allow_html=True)
                    elif c2.button("Verbinden", key=f"sg-{s['bundle']}"):
                        session.connect(s["bundle"])
                        st.rerun()

    st.markdown("#### Alle Bundles")
    filt = st.segmented_control("Art", ["Alle", "Portfolio", "Kunde"], default="Alle", label_visibility="collapsed")
    infos = tools.list_bundles()
    if filt and filt != "Alle":
        infos = [i for i in infos if KIND_LABEL.get(i["kind"]) == filt]
    cols = st.columns(3)
    for n, i in enumerate(infos):
        with cols[n % 3].container(border=True):
            st.markdown(f"**{bundle_title(i['id'])}** <span class='kb-pill muted'>{KIND_LABEL.get(i['kind'], '')}</span>",
                        unsafe_allow_html=True)
            st.markdown(f"<span class='kb-meta'>{i['team']}</span>", unsafe_allow_html=True)
            st.write(i["description"][:180] + ("…" if len(i["description"]) > 180 else ""))
            access_txt = ("vollständig" if len(i["your_access"]) == 3 else
                          "kein Zugriff" if not i["your_access"] else "nur " + ", ".join(i["your_access"]))
            st.markdown(f"<span class='kb-meta'>{i['concepts']} Konzepte · Stand {i['updated'] or '–'}<br>"
                        f"Für dich sichtbar: {i['visible_concepts']} ({access_txt})</span>",
                        unsafe_allow_html=True, help=i["access_reason"])
            on = st.toggle("Mit Agent verbunden", value=i["connected"], key=f"tg-{i['id']}-{i['connected']}",  # Key mit Status: sonst überschreibt alter Widget-Wert die Auswahl
                           disabled=not i["visible_concepts"])
            if on != i["connected"]:
                (session.connect if on else session.disconnect)(i["id"])
                st.rerun()

# ---------------------------------------------------------------- Tab 2: so sieht der Agent die Bundles
with tab_preview:
    st.markdown("Genau das bekommt dein Agent – gleiche Werkzeuge, gleiche Rechte.")
    if not sess["selected"]:
        st.info("Verbinde zuerst ein Bundle.")
    else:
        q = st.text_input("Suche in den verbundenen Bundles", key="pv-q",
                          placeholder="z. B. maintenance deadline, \"clean core\", Ferrostahl IT strategy")
        cid = st.text_input("Konzept öffnen (ID aus der Trefferliste)", key="pv-id",
                            placeholder="z. B. portfolio/sap:items/rise-path")
        if q.strip():
            st.markdown(tools.search(q))
        if cid.strip():
            with st.container(border=True):
                st.markdown(tools.open_concept(cid))
            with st.expander("Links dieses Konzepts"):
                st.markdown(tools.follow_links(cid))

# ---------------------------------------------------------------- Tab 3: Zugriffsprotokoll
with tab_log:
    entries = access.read_log(sess.get("session_id"))
    allowed = sum(e["decision"] == "allowed" for e in entries)
    denied = len(entries) - allowed
    c1, c2, c3 = st.columns(3)
    for col, num, label in ((c1, len(entries), "Zugriffe in dieser Sitzung"), (c2, allowed, "erlaubt"),
                            (c3, denied, "verweigert")):
        col.markdown(f"<div class='kb-num'>{num}</div><div class='kb-label'>{label}</div>", unsafe_allow_html=True)
    if entries:
        only_denied = st.toggle("Nur Verweigerungen")
        rows = [e for e in reversed(entries) if not only_denied or e["decision"] == "denied"]
        st.dataframe(
            [{"Zeit": e["ts"][11:], "Aktion": e["action"], "Konzept": e["concept"],
              "Entscheidung": "erlaubt" if e["decision"] == "allowed" else "verweigert",
              "Grund": e["reason"], "Suche": e.get("query", "")} for e in rows],
            hide_index=True, width="stretch",
        )
        st.download_button("Protokoll exportieren (JSON)", json.dumps(entries, ensure_ascii=False, indent=1),
                           file_name=f"access-log-{sess['session_id']}-{datetime.now():%H%M}.json",
                           mime="application/json")
    else:
        st.caption("Noch keine Zugriffe. Sobald dein Agent Bundles nutzt, erscheint hier jeder Zugriff.")

# ---------------------------------------------------------------- Tab 4: Agent
with tab_agent:
    st.markdown("#### Dein Agent ist bereits eingerichtet")
    st.markdown("Öffne **OpenCode** in diesem Projektordner. Er nutzt automatisch die 3C-Bundles – "
                "und zwar nur die, die du hier verbunden hast.")
    st.markdown("Du kannst dem Agenten auch einfach sagen: *„Verbinde das SAP-Portfolio“* oder "
                "*„Welche Bundles passen zu Cloud-Betrieb?“*.")
    st.markdown("#### Aktuell sieht dein Agent")
    if sess["selected"]:
        for bid in sess["selected"]:
            st.markdown(f"<span class='kb-pill'>{bid}</span>", unsafe_allow_html=True)
    else:
        st.caption("Nichts – verbinde zuerst ein Bundle.")
    if platform.errors:
        st.warning("Registry-Probleme: " + "; ".join(platform.errors))
