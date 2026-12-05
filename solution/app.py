"""OpenBrain (by Cumulus Cloud Consulting) – Oberfläche: eine Seite, drei Spalten (Quellen | Eingabe | Studio).

Prinzip wie NotebookLM, eigenes Design. Start (im Repo-Ordner):  streamlit run solution/app.py
Persona und Bundle-Auswahl landen in .state/session.json und gelten beim nächsten
Werkzeugaufruf des OpenCode-Agenten – ohne CLI, Config oder Neustart.
Alle Inhalte kommen über kb.tools, also mit denselben Rechten und demselben Log wie der Agent.
"""
from __future__ import annotations

import base64
import html
import json
import re
import sys
from datetime import datetime
from pathlib import Path

import streamlit as st

sys.path.insert(0, str(Path(__file__).parent))

LOGO_DIR = Path(__file__).resolve().parent.parent / "assets" / "logo"
_icon = LOGO_DIR / "openbrain-mark-256.png"
st.set_page_config(page_title="OpenBrain", page_icon=str(_icon) if _icon.exists() else None,
                   layout="wide", initial_sidebar_state="collapsed")

try:
    from kb import access, session, tools  # noqa: E402
    from kb.registry import REPO_DIR, SOLUTION_DIR, get_platform  # noqa: E402
    from ui import chat, check, rechte, runner  # noqa: E402
    platform = get_platform()
except Exception as exc:  # Demo darf nie mit Traceback enden
    st.error("Die Bundles konnten nicht geladen werden.")
    st.caption(f"{type(exc).__name__}: {exc}")
    st.stop()

css = SOLUTION_DIR / "ui" / "style.css"
if css.exists():
    st.markdown(f"<style>{css.read_text(encoding='utf-8')}</style>", unsafe_allow_html=True)

KIND_LABEL = {"account": "Kunden", "portfolio": "Portfolios"}
UPLOAD_DIR = SOLUTION_DIR / "eingaben"  # nicht in .state: das darf der Agent nicht lesen
OUT_ROOT = SOLUTION_DIR / "ausgaben"     # einziger Ordner, in den der Agent schreiben darf
UID_RE = re.compile(r"\*\*(.+?)\*\* `([^`]+:[^`]+)`(?: · ([^·\n]*))?")
MD_LINK_RE = re.compile(r"\[([^\]]+)\]\((?!https?://)[^)]*\)")


def call(fn, *args, default=None, **kwargs):
    """Werkzeug aufrufen, Fehler als verständlichen Satz zeigen statt als Traceback."""
    try:
        return fn(*args, **kwargs)
    except Exception as exc:
        st.error("Das hat nicht geklappt. Bitte noch einmal versuchen.")
        st.caption(f"{getattr(fn, '__name__', 'Aufruf')}: {type(exc).__name__}: {exc}")
        return default


def esc(value) -> str:
    """Text aus Bundles/Policy vor dem Einbau in HTML entschärfen."""
    return html.escape(str(value or ""))


def masked(entry: dict) -> str:
    """Verweigerte Konzepte nur mit Bundle zeigen: auch ein Pfad kann Vertrauliches verraten."""
    uid = str(entry.get("concept") or "")
    if entry.get("decision") == "allowed":
        return uid
    return (uid.split(":", 1)[0] + ":…") if ":" in uid else "…"


def safe_name(value: str) -> str:
    """Persona-ID als Ordnername (keine Pfadteile)."""
    return re.sub(r"[^A-Za-z0-9_-]+", "-", str(value or "ohne-persona")).strip("-") or "ohne-persona"


def bundle_title(bid: str) -> str:
    """Lesbarer Name aus der Bundle-ID: kurze Wörter groß (AI), sonst normal (Commercial Models)."""
    words = bid.split("/", 1)[-1].replace("-", " ").split()
    return " ".join(w.upper() if len(w) <= 2 else w.capitalize() for w in words)


def fmt_date(value) -> str:
    try:
        return datetime.fromisoformat(str(value)[:10]).strftime("%d.%m.%Y")
    except ValueError:
        return "unbekannt"


def key_of(value: str) -> str:
    return re.sub(r"[^A-Za-z0-9_-]+", "-", value)


def parse_items(markdown: str) -> list[tuple[str, str, str]]:
    """(Titel, uid, Typ) aus der Textausgabe der Werkzeuge."""
    return [(t, uid, (typ or "").strip()) for t, uid, typ in UID_RE.findall(markdown or "")]


def persona_label(p: dict) -> str:
    teams = ", ".join(bundle_title(t) for t in (p.get("teams") or [])) or "ohne Team"
    return f"{p.get('name', '?')} · {teams}"


# ---------------------------------------------------------------- Sitzung
personas = access.personas()
sess = session.load()


def on_persona_change() -> None:
    """Wechsel = neue session_id, leere Auswahl, leerer Chat."""
    pick = st.session_state.get("persona_pick")
    if pick and chat.any_running():
        st.session_state["persona_pick"] = session.load().get("persona")
        st.toast("Erst die laufende Antwort abwarten oder abbrechen.")
        return
    if pick:
        session.start(pick)
        for k in [k for k in st.session_state if k.startswith(("chat_", "pv_", "q_"))]:
            del st.session_state[k]
        st.toast(f"Neue Sitzung für {personas[pick]['name']} gestartet.")


def set_connected(bid: str, on: bool) -> None:
    (session.connect if on else session.disconnect)(bid)


# ---------------------------------------------------------------- Nebenansicht (gefiltert)
def push_view(uid: str) -> None:
    st.session_state.viewer.append(uid)


def pop_view() -> None:
    if len(st.session_state.viewer) > 1:
        st.session_state.viewer.pop()


@st.dialog("Konzept lesen", width="large", position="right")
def concept_view() -> None:
    stack = st.session_state.get("viewer") or []
    if not stack:
        return
    uid = stack[-1]
    if len(stack) > 1:
        st.button("Zurück", on_click=pop_view, key=f"back_{len(stack)}")
    text = call(tools.open_concept, uid, default=tools.NOT_AVAILABLE)
    if text.startswith("#"):
        # relative Links funktionieren im Browser nicht → als Text, unten zum Folgen
        st.markdown(MD_LINK_RE.sub(r"\1", text))
    else:
        st.info(text)
        return
    links = call(tools.follow_links, uid, default="") or ""
    out_part, _, in_part = links.partition("### Wird verlinkt von")
    for label, part in (("Verweist auf", out_part), ("Wird verlinkt von", in_part)):
        items = parse_items(part.split("### Verweist auf")[-1])
        items = [i for i in items if i[1] != uid]
        if items:
            st.markdown(f'<p class="kb-col-title">{label}</p>', unsafe_allow_html=True)
            for n, (title, target, _) in enumerate(items):
                st.button(title, key=f"lnk_{len(stack)}_{label}_{n}", on_click=push_view,
                          args=(target,), width="stretch", help=target)


def open_view(uid: str) -> None:
    st.session_state.viewer = [uid]
    concept_view()


# ---------------------------------------------------------------- Marke (Logo aus assets/logo, eine Quelle für alles)
def logo_html(height: int) -> str:
    """Logo als <picture>: helle oder dunkle Variante je nach Farbschema."""
    def b64(name: str) -> str:
        try:
            return base64.b64encode((LOGO_DIR / name).read_bytes()).decode("ascii")
        except OSError:
            return ""
    light, dark = b64("openbrain-logo-transparent-web.png"), b64("openbrain-logo-dark-web.png")
    if not light:
        return f'<div class="kb-brand" style="font-size:{height // 2}px">OpenBrain</div>'
    return (f'<picture class="kb-logo"><source srcset="data:image/png;base64,{dark}" '
            f'media="(prefers-color-scheme: dark)"><img src="data:image/png;base64,{light}" '
            f'alt="OpenBrain by Cumulus Cloud Consulting" style="height:{height}px"></picture>')


def login(pid: str) -> None:
    st.session_state["persona_pick"] = pid
    on_persona_change()


if not personas:
    st.warning("Keine Personas gefunden. Bitte solution/policy.yaml prüfen.")
    st.stop()
if platform.errors:
    st.warning("Hinweise aus der Registry: " + "; ".join(platform.errors))

# ---------------------------------------------------------------- Startseite (noch keine Persona)
if sess.get("persona") not in personas:
    st.markdown(f'''<div class="kb-hero">{logo_html(112)}
<h1>Vom Ausschreibungstext zum belegten Angebot.</h1>
<p>OpenBrain verbindet deinen Agenten mit dem Wissen von 3C: Kunden, Leistungen, Referenzen und
Preismodelle. Jede Aussage hat eine Quelle, und jeder sieht nur, was er sehen darf.</p></div>
<div class="kb-steps">
<div><span>1</span><b>Quellen verbinden</b><p>Thema eingeben, passende Bundles werden vorgeschlagen. Ein Klick verbindet sie mit dem Agenten.</p></div>
<div><span>2</span><b>Ausschreibung geben</b><p>Text einfügen oder Datei hochladen. Der Agent zieht die Anforderungen heraus.</p></div>
<div><span>3</span><b>Belegtes Angebot</b><p>Präsentation, Bid Note, Quellenkarte und Denkschritte, automatisch geprüft.</p></div>
</div>
<p class="kb-col-title kb-center">Wer bist du?</p>''', unsafe_allow_html=True)
    _, mid, _ = st.columns([1, 3, 1])
    with mid:
        cols = st.columns(min(len(personas), 4))
        for n, (pid, p) in enumerate(personas.items()):
            with cols[n % len(cols)].container(key=f"persona-{key_of(pid)}"):
                st.markdown(f'<div class="kb-persona"><b>{esc(p.get("name"))}</b>'
                            f'<span class="kb-meta">{esc(p.get("role"))}</span></div>', unsafe_allow_html=True)
                st.button("Anmelden", key=f"login_{pid}", on_click=login, args=(pid,), width="stretch")
    st.stop()

# ---------------------------------------------------------------- Kopfzeile
head_l, head_r = st.columns([3, 2], vertical_alignment="bottom")
with head_l:
    st.markdown(logo_html(48), unsafe_allow_html=True)
with head_r:
    ids = list(personas)
    current = sess.get("persona") if sess.get("persona") in personas else None
    st.selectbox("Angemeldet als", ids, index=ids.index(current) if current else None, key="persona_pick",
                 format_func=lambda pid: persona_label(personas[pid]), placeholder="Persona wählen",
                 on_change=on_persona_change,
                 disabled=any(runner.is_running(k) for k in list(runner.RUNS)) or chat.any_running())
    sess = session.load()
    if sess.get("persona") in personas:
        me = personas[sess["persona"]]
        st.markdown(f'<div class="kb-who">{esc(me.get("role"))}</div>', unsafe_allow_html=True)
        with st.container(key="rechte"), st.popover("Was darf ich sehen?"):
            rechte.render(platform, sess["persona"], me)

sid = sess.get("session_id") or "-"
selected = sess.get("selected", [])
st.markdown('<div class="kb-divider"></div>', unsafe_allow_html=True)
col_src, col_in, col_studio = st.columns([1.2, 1.5, 1.1], gap="large")

# ---------------------------------------------------------------- Quellen
with col_src:
    st.markdown('<p class="kb-col-title">Quellen</p>', unsafe_allow_html=True)
    topic = st.text_input("Thema", key=f"q_topic_{sid}", label_visibility="collapsed",
                          placeholder="Worum geht es? z. B. ein Thema aus der Ausschreibung")
    if topic.strip():
        with st.spinner("Suche passende Bundles …"):
            sugg = call(tools.suggest_bundles, topic, default=[]) or []
        if not sugg:
            st.markdown('<div class="kb-empty">In den für dich sichtbaren Bundles passt nichts dazu. '
                        'Versuch andere oder englische Begriffe.</div>', unsafe_allow_html=True)
        else:
            open_ids = [s["bundle"] for s in sugg if not s["connected"]]
            if open_ids:
                st.button(f"Alle {len(open_ids)} Vorschläge verbinden", width="stretch",
                          on_click=session.set_selected, args=(selected + open_ids,))
            for s in sugg:
                with st.container(key=f"sugg-{key_of(s['bundle'])}"):
                    c1, c2 = st.columns([4, 2], vertical_alignment="center")
                    c1.markdown(f"**{bundle_title(s['bundle'])}**  \n"
                                f"<span class='kb-meta'>{s['hits']} passende Inhalte · z. B. "
                                f"{esc(' · '.join(s['examples'][:2]))}</span>", unsafe_allow_html=True)
                    if s["connected"]:
                        c2.markdown("<span class='kb-pill'>verbunden</span>", unsafe_allow_html=True)
                    else:
                        c2.button("Verbinden", key=f"sg_{s['bundle']}", on_click=set_connected,
                                  args=(s["bundle"], True))
        if selected:
            hits = parse_items(call(tools.search, topic, None, 6, default="") or "")
            if hits:
                st.markdown('<p class="kb-col-title">Treffer in verbundenen Bundles</p>', unsafe_allow_html=True)
                for n, (title, uid, typ) in enumerate(hits):
                    if st.button(title, key=f"hit_{n}_{uid}", width="stretch", help=f"{uid} · {typ}"):
                        open_view(uid)

    with st.popover("Konzept per ID öffnen", width="stretch"):
        cid = st.text_input("ID", key=f"pv_id_{sid}", label_visibility="collapsed",
                            placeholder="bundle:pfad, z. B. aus einer Antwort des Agenten")
        if st.button("Öffnen", disabled=not cid.strip(), key="pv_open"):
            open_view(cid.strip())

    infos = call(tools.list_bundles, default=[]) or []
    st.markdown(f'<p class="kb-count"><b>{len(selected)}</b> von {len(infos)} Bundles mit deinem Agenten '
                f'verbunden</p>', unsafe_allow_html=True)
    groups: dict[str, list] = {}
    for i in infos:
        groups.setdefault(i["kind"], []).append(i)
    for kind, items in groups.items():
        st.markdown(f'<p class="kb-col-title">{KIND_LABEL.get(kind, kind.title())}</p>', unsafe_allow_html=True)
        for i in items:
            with st.container(key=f"card-{key_of(i['id'])}"):
                lv = i["your_access"]
                access_txt = ("alles sichtbar" if len(lv) == 3 else "kein Zugriff" if not lv
                              else f"{i['visible_concepts']} sichtbar · nur {', '.join(lv)}")
                # Key mit Status: sonst überschreibt ein alter Widget-Wert die Auswahl aus session.json
                on = st.checkbox(f"**{bundle_title(i['id'])}**", value=i["connected"],
                                 key=f"tg_{sid}_{i['id']}_{i['connected']}", disabled=not i["visible_concepts"])
                if on != i["connected"]:
                    set_connected(i["id"], on)
                    st.rerun()
                desc = i.get("description") or "Keine Beschreibung hinterlegt."
                st.markdown(f'<div class="kb-desc" title="{esc(i.get("access_reason"))}">{esc(desc)}</div>'
                            f'<div class="kb-meta">{esc(i.get("team") or "Team unbekannt")}<br>'
                            f'{i["concepts"]} Konzepte · Stand {fmt_date(i.get("updated"))} · {access_txt}</div>',
                            unsafe_allow_html=True)

# ---------------------------------------------------------------- Eingabe für den Agenten
out_dir = OUT_ROOT / safe_name(sess["persona"])
out_rel = out_dir.relative_to(REPO_DIR).as_posix()
run_key = out_rel


@st.fragment(run_every=3)
def run_status() -> None:
    """Fortschritt eines Agent-Laufs; lädt die Seite neu, sobald er fertig ist."""
    stat = runner.status(run_key)
    if not stat:
        return
    flag = f"run_seen_done_{run_key}"
    if stat["running"]:
        st.session_state[flag] = False
        st.info(f"Der Agent arbeitet … {stat['seconds'] // 60}:{stat['seconds'] % 60:02d} min")
        st.button("Abbrechen", key="run_stop", on_click=runner.stop, args=(run_key,))
    elif stat["returncode"] == 0:
        st.success(f"Fertig nach {stat['seconds'] // 60}:{stat['seconds'] % 60:02d} min. Ergebnisse im Studio.")
    else:
        st.warning(f"Der Agent wurde beendet (Code {stat['returncode']}). Details im Verlauf.")
    with st.expander("Verlauf des Agenten"):
        st.code(stat["tail"] or "Noch keine Ausgabe.", language=None)
    if not stat["running"] and not st.session_state.get(flag):
        st.session_state[flag] = True
        st.rerun(scope="app")  # Studio zeigt die neuen Dateien


with col_in:
    tab_chat, tab_offer = st.tabs(["Fragen", "Angebot"])
    with tab_chat:
        try:
            chat.render(out_dir, sid, selected, open_view)
        except Exception as exc:  # Chat darf die Seite nie mitreißen
            st.error(f"Der Chat ist gerade nicht verfügbar: {exc}")
    with tab_offer:
        st.markdown('<p class="kb-col-title">Ausschreibung oder Situation</p>', unsafe_allow_html=True)
        if not selected:
            st.markdown('<div class="kb-empty">Verbinde links mindestens ein Bundle. Dein Agent nutzt nur, '
                        'was hier verbunden ist.</div>', unsafe_allow_html=True)
        up = st.file_uploader("Datei (.md oder .txt)", type=["md", "txt"], key=f"chat_up_{sid}")
        text = st.text_area("Oder Text einfügen", key=f"chat_text_{sid}", height=160,
                            placeholder="Situation, Frage oder Ausschreibungstext")
        if st.button("Für den Agenten bereitstellen", disabled=not (up or text.strip()), key="chat_save"):
            try:
                UPLOAD_DIR.mkdir(parents=True, exist_ok=True)
                raw = up.getvalue().decode("utf-8", errors="replace") if up else text
                name = re.sub(r"[^A-Za-z0-9._-]+", "-", Path(up.name).stem if up else "eingabe")[:40]
                target = UPLOAD_DIR / f"{datetime.now():%H%M%S}-{name}.md"
                target.write_text(raw, encoding="utf-8")
                rel = target.resolve()
                st.session_state[f"chat_file_{sid}"] = (rel.relative_to(REPO_DIR).as_posix()
                                                        if rel.is_relative_to(REPO_DIR) else rel.as_posix())
            except Exception as exc:
                st.error(f"Die Eingabe konnte nicht gespeichert werden: {exc}")
        saved = st.session_state.get(f"chat_file_{sid}")
        if saved:
            prompt = (f"Nutze den Skill bundles-kombinieren. Eingabe: {saved}. Erstelle das vollständige "
                      f"Angebot (A, B, C, D) und lege die Dateien im Ordner {out_rel}/ ab.")
            if runner.available():
                running = runner.is_running(run_key)
                if st.button("Agent starten", type="primary", disabled=running or not selected, key="run_start",
                             help=f"Startet OpenCode mit {runner.model_label()}. Jeder Lauf kostet Guthaben."):
                    err = runner.start(run_key, prompt, out_dir)
                    if err:
                        st.error(err)
                    else:
                        st.toast("Agent gestartet.")
                st.caption(f"Modell: {runner.model_label()} · jeder Lauf kostet Guthaben")
            st.markdown('<div class="kb-meta">Oder selbst in OpenCode einfügen:</div>', unsafe_allow_html=True)
            st.code(prompt, language=None)
        run_status()
        st.markdown('<div class="kb-meta">OpenCode läuft im Repo-Ordner. Der Agent sieht nur die verbundenen '
                    'Bundles und nur, was deine Persona darf. Änderungen hier gelten sofort.</div>',
                    unsafe_allow_html=True)


# ---------------------------------------------------------------- Studio
ARTIFACTS = [
    ("A", "Angebotspräsentation", "A-praesentation.html", "für den Kunden"),
    ("B", "Interne Bid Note", "B-bid-note.md", "nur intern"),
    ("C", "Quellenkarte", "C-quellenkarte.md", "Aussage → Beleg"),
    ("D", "Denkschritte", "D-denkschritte.md", "Weg zur Antwort"),
]


@st.dialog("Ergebnis", width="large")
def artifact_view(code: str) -> None:
    _, label, fname, _ = next(a for a in ARTIFACTS if a[0] == code)
    path = out_dir / fname
    try:
        content = path.read_text(encoding="utf-8", errors="replace")
    except OSError:
        st.info("Diese Datei gibt es noch nicht.")
        return
    st.markdown(f"#### {code} · {label}")
    st.caption(f"{out_rel}/{fname} · erstellt {datetime.fromtimestamp(path.stat().st_mtime):%d.%m. %H:%M}")
    st.download_button("Herunterladen", content, file_name=fname, key=f"dl_{code}",
                       mime="text/html" if fname.endswith(".html") else "text/markdown")
    if fname.endswith(".html"):
        # data:-URL = eigener, isolierter Ursprung: Agenten-HTML kommt nicht an die App heran
        data = base64.b64encode(content.encode("utf-8")).decode("ascii")
        st.iframe(f"data:text/html;charset=utf-8;base64,{data}", height=720)
    else:
        st.markdown(content)


with col_studio:
    st.markdown('<p class="kb-col-title">Studio</p>', unsafe_allow_html=True)
    any_file = False
    for code, label, fname, hint in ARTIFACTS:
        path = out_dir / fname
        exists = path.exists()
        any_file |= exists
        when = f"{datetime.fromtimestamp(path.stat().st_mtime):%H:%M}" if exists else ""
        with st.container(key=f"art-{code}-{'on' if exists else 'off'}"):
            c1, c2 = st.columns([4, 2], vertical_alignment="center")
            c1.markdown(f'<div class="kb-art"><span class="kb-art-code">{code}</span><div><b>{label}</b><br>'
                        f'<span class="kb-meta">{hint}<br>{"erstellt " + when if exists else "noch offen"}</span>'
                        f'</div></div>', unsafe_allow_html=True)
            if exists and c2.button("Öffnen", key=f"studio_{code}", type="tertiary", width="stretch"):
                artifact_view(code)
    if not any_file:
        st.markdown('<div class="kb-empty">Noch keine Ergebnisse für diese Persona. Ausschreibung '
                    'bereitstellen und den Agenten starten.</div>', unsafe_allow_html=True)
    else:
        st.markdown('<p class="kb-col-title" style="margin-top:16px">Prüfung</p>', unsafe_allow_html=True)
        result = call(check.run, out_dir, platform, sess["persona"], access.can_read, default=None)
        if result:
            label = {"ok": "OK", "warn": "Hinweis", "fail": "Fehler"}
            st.markdown("".join(f'<div class="kb-check"><span class="kb-flag {lvl}">{label[lvl]}</span>'
                                f'{esc(text)}</div>' for lvl, text in result["findings"]), unsafe_allow_html=True)
            if result["stats"]:
                st.markdown('<div class="kb-meta">' + " · ".join(f"{v} {esc(k)}" for k, v in result["stats"].items())
                            + "</div>", unsafe_allow_html=True)

    entries = call(access.read_log, sess.get("session_id"), default=[]) or []
    allowed = sum(e.get("decision") == "allowed" for e in entries)
    used = sorted({str(e.get("concept", "")).split(":", 1)[0] for e in entries
                   if e.get("decision") == "allowed" and ":" in str(e.get("concept", ""))})
    st.markdown('<p class="kb-col-title" style="margin-top:24px">Zugriffe in dieser Sitzung</p>',
                unsafe_allow_html=True)
    c1, c2, c3 = st.columns(3)
    for col, num, label in ((c1, len(used), "Bundles genutzt"), (c2, allowed, "erlaubt"),
                            (c3, len(entries) - allowed, "verweigert")):
        col.markdown(f"<div class='kb-num'>{num}</div><div class='kb-label'>{label}</div>", unsafe_allow_html=True)
    if used:
        st.markdown(" ".join(f"<span class='kb-pill muted'>{esc(b)}</span>" for b in used), unsafe_allow_html=True)
    if entries:
        with st.expander("Zugriffsprotokoll"):
            only_denied = st.toggle("Nur Verweigerungen", key=f"pv_denied_{sid}")
            rows = [e for e in reversed(entries) if not only_denied or e.get("decision") == "denied"]
            st.dataframe([{"Zeit": e.get("ts", "")[11:], "Aktion": e.get("action"), "Konzept": masked(e),
                           "Entscheidung": "erlaubt" if e.get("decision") == "allowed" else "verweigert",
                           "Grund": e.get("reason")} for e in rows], hide_index=True, width="stretch", height=260)
            st.download_button("Protokoll exportieren (JSON)",
                               json.dumps([dict(e, concept=masked(e)) for e in entries], ensure_ascii=False, indent=1),
                               file_name=f"access-log-{sid}-{datetime.now():%H%M}.json", mime="application/json")
    else:
        st.markdown('<div class="kb-empty">Noch keine Zugriffe. Jede Suche und jedes Öffnen – von dir oder '
                    'deinem Agenten – erscheint hier mit Entscheidung und Grund.</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="kb-meta">Sitzung {sid}</div>', unsafe_allow_html=True)
