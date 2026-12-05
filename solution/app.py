"""OpenBrain (by Cumulus Cloud Consulting) – Oberfläche mit Startseite (Chat + Studio) und vier
Bereichen: Bundles, Wissensnetz, Angebot, Zugriffe. Navigation oben, Einstellungen hinter dem Zahnrad.

Aufbau und Look angelehnt an NotebookLM (Panels, farbige Werkzeug-Kacheln), eigenes Design. Start (im Repo-Ordner):  streamlit run solution/app.py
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
    from ui import angebote, chat, check, graph, rechte, runner, tokens  # noqa: E402
    from ui.i18n import LANG_KEY, lang, t  # noqa: E402
    platform = get_platform()
except Exception as exc:  # Demo darf nie mit Traceback enden
    st.error("Die Bundles konnten nicht geladen werden. / The bundles could not be loaded.")
    st.caption(f"{type(exc).__name__}: {exc}")
    st.stop()

# Hell/Dunkel: echtes Streamlit-Theme (config.toml), Umschalter speichert die Wahl wie das Einstellungsmenü
IS_DARK = (getattr(st.context.theme, "type", None) or "light") == "dark"
css = SOLUTION_DIR / "ui" / "style.css"
if css.exists():
    st.markdown(f"<style>{css.read_text(encoding='utf-8')}"
                f':root{{--kb-up-hint:"{t('upload_hint')}";--kb-up-btn:"{t('upload_btn')}"}}</style>'
                + ('<span class="kb-theme-dark"></span>' if IS_DARK else ""), unsafe_allow_html=True)


def on_theme_change() -> None:
    st.session_state["_theme_apply"] = st.session_state.get("theme_pick")


# Theme-Wechsel aus dem letzten Lauf anwenden: gleicher Speicherplatz wie Streamlits eigenes Menü, dann neu laden
_pick = st.session_state.pop("_theme_apply", None)
if _pick in ("light", "dark") and (_pick == "dark") != IS_DARK:
    st.html("<script>localStorage.setItem('stActiveTheme-' + window.location.pathname + '-v2', "
            f"JSON.stringify('{_pick.capitalize()}')); window.location.reload();</script>",
            unsafe_allow_javascript=True)


def settings() -> None:
    """Zahnrad oben rechts: Sprache (DE/EN) und Darstellung (Sonne/Mond) als Schiebeschalter."""
    with st.popover("", icon=":material/settings:", help=t("settings"), key="kb-settings"):
        st.markdown(f'<p class="kb-pop-title">{t("settings")}</p>', unsafe_allow_html=True)
        with st.container(horizontal=True, vertical_alignment="center", key="kb-set-lang"):
            st.markdown(f'<span class="kb-set-label">{t("lang_label")}</span>', unsafe_allow_html=True)
            st.segmented_control(t("lang_label"), ["DE", "EN"], required=True, default="DE", key=LANG_KEY,
                                 bind="query-params", label_visibility="collapsed")
        with st.container(horizontal=True, vertical_alignment="center", key="kb-set-theme"):
            st.markdown(f'<span class="kb-set-label">{t("theme_label")}</span>', unsafe_allow_html=True)
            st.segmented_control(t("theme_label"), ["light", "dark"], required=True,
                                 format_func=lambda v: ":material/light_mode:" if v == "light" else ":material/dark_mode:",
                                 default="dark" if IS_DARK else "light", key="theme_pick",
                                 on_change=on_theme_change, label_visibility="collapsed")
        model_setting()


def model_option_label(mid: str) -> str:
    if not mid:
        env = runner._env_value("LLM_MODEL")
        return t("model_default", model=env.removeprefix("openrouter/")) if env else t("model_default_none")
    m = next((x for x in runner.models() if x["key"] == mid), None)
    if not m:
        return mid
    art = t(f"model_art_{m['art']}") if m["art"] in ("schnell", "gruendlich") else m["art"]
    return f"{m['name']} · {art}" if art else m["name"]


def on_model_change() -> None:
    """Nur Werte aus solution/modelle.yaml annehmen; gemerkt in session.json (gilt für Chat und Agent-Start)."""
    choose_model(st.session_state.get("model_pick") or "")


def choose_model(pick: str) -> None:
    try:
        ok = runner.set_chosen(pick or None)
    except Exception as exc:
        st.session_state["_model_err"] = f"{type(exc).__name__}: {exc}"
        return
    if not ok:
        st.session_state["_model_err"] = t("model_rejected")
        return
    st.toast(t("model_set", model=runner.model_label()))


def model_setting() -> None:
    """Auswahl „Modell“: Standard aus .env + feste Liste aus solution/modelle.yaml."""
    try:
        options = [""] + [m["key"] for m in runner.models()]
        # Wert vor dem Widget setzen: das Modell kann auch am Eingabefeld gewechselt worden sein
        st.session_state["model_pick"] = runner.chosen_key() or ""
        busy = model_busy()
        with st.container(horizontal=True, vertical_alignment="center", key="kb-set-model"):
            st.markdown(f'<span class="kb-set-label">{t("model_label")}</span>', unsafe_allow_html=True)
            st.selectbox(t("model_label"), options,
                         format_func=model_option_label, key="model_pick", on_change=on_model_change,
                         label_visibility="collapsed", width=230, disabled=busy,
                         help=t("model_locked") if busy else t("model_help"))
        if err := runner.models_error():
            st.caption(t("model_list_error", err=err))
        if prob := runner.model_problem():
            st.warning(t(prob[0], **prob[1]))
        if err := st.session_state.pop("_model_err", None):
            st.error(err)
    except Exception as exc:  # Einstellungsmenü darf die Kopfzeile nie mitreißen
        st.caption(f"{t('model_label')}: {type(exc).__name__}: {exc}")


def model_busy() -> bool:
    """Während eine Antwort oder ein Angebot läuft, bleibt das Modell fest."""
    return chat.any_running() or any(runner.is_running(k) for k in list(runner.RUNS))


def model_chip() -> None:
    """Am Eingabefeld: aktuelles Modell als Chip; Klick zeigt die Liste und „Modell anbinden …“."""
    try:
        busy = model_busy()
        current = runner.chosen_key() or ""
        with st.container(horizontal=True, horizontal_alignment="center", vertical_alignment="center", gap="small",
                          key="kb-model-row"):
            with st.popover(runner.model_label(), icon=":material/neurology:", key="kb-model-chip",
                            disabled=busy, help=t("model_locked") if busy else t("model_chip_help")):
                st.markdown(f'<p class="kb-pop-title">{t("model_pick_title")}</p>', unsafe_allow_html=True)
                for n, key in enumerate([""] + [m["key"] for m in runner.models()]):
                    st.button(model_option_label(key), key=f"model_opt_{n}", width="stretch",
                              type="primary" if key == current else "tertiary", disabled=key == current,
                              on_click=choose_model, args=(key,))
                st.markdown('<div class="kb-divider"></div>', unsafe_allow_html=True)
                if st.button(t("conn_open"), key="model_connect", icon=":material/add_link:", type="tertiary",
                             width="stretch"):
                    connect_dialog()
            if prob := runner.model_problem():
                st.markdown(f'<span class="kb-meta kb-warn">{esc(t(prob[0], **prob[1]))}</span>',
                            unsafe_allow_html=True)
        if err := st.session_state.pop("_model_err", None):
            st.error(err)
    except Exception as exc:  # Chat darf nie mitgerissen werden
        st.caption(f"{t('model_label')}: {type(exc).__name__}: {exc}")


@st.dialog(t("conn_title"), width="medium")
def connect_dialog() -> None:
    """Weiteres Modell anbinden: Anbieter → API-Key (nur lokal in .env) → Modell aus OpenCodes Liste."""
    st.markdown(f'<div class="kb-meta">{t("conn_intro")}</div>', unsafe_allow_html=True)
    provs = list(runner.PROVIDERS)
    prov = st.selectbox(t("conn_provider"), provs, format_func=lambda p: runner.PROVIDERS[p][0], key="conn_prov")
    has_key = runner.provider_key_available(prov)
    if has_key:
        st.markdown(f'<div class="kb-meta">✓ {t("conn_key_ok")}</div>', unsafe_allow_html=True)
    if not has_key or st.toggle(t("conn_key_replace"), key=f"conn_replace_{prov}"):
        api_key = st.text_input(t("conn_key"), type="password", key=f"conn_key_{prov}", help=t("conn_key_help"),
                                placeholder=runner.PROVIDERS[prov][1])
        if st.button(t("conn_key_save"), key="conn_key_save", disabled=not api_key.strip()):
            err = runner.save_key(prov, api_key)
            st.session_state.pop(f"conn_key_{prov}", None)
            if err:
                st.error(t(err))
            else:
                st.success(t("conn_key_saved"))
                has_key = True
    if not has_key:
        return
    with st.spinner(t("conn_loading")):
        ids, err = runner.provider_models(prov)
    if err:
        st.error(t(err))
        return
    known = {m["key"] for m in runner.models()}
    ids = [i for i in ids if f"{prov}/{i}" not in known]
    mid = st.selectbox(t("conn_model"), ids, index=None, placeholder=t("conn_model_ph"), key=f"conn_model_{prov}")
    name = st.text_input(t("conn_name"), key="conn_name", max_chars=60)
    art = st.segmented_control(t("conn_art"), ["schnell", "gruendlich"], format_func=lambda a: t(f"model_art_{a}"),
                               key="conn_art")
    st.caption(t("conn_cost_note", provider=runner.PROVIDERS[prov][0]))
    if st.button(t("conn_add"), type="primary", key="conn_add", disabled=not mid or model_busy()):
        err = runner.add_model(prov, mid, name, art or "")
        if err:
            st.error(t(err))
            return
        choose_model(f"{prov}/{mid}")
        st.toast(t("conn_added", model=name.strip() or mid))
        st.rerun()


OUT_ROOT = SOLUTION_DIR / "ausgaben"     # einziger Ordner, in den der Agent schreiben darf
UID_RE = re.compile(r"\*\*(.+?)\*\* `([^`]+:[^`]+)`(?: · ([^·\n]*))?")
MD_LINK_RE = re.compile(r"\[([^\]]+)\]\((?!https?://)[^)]*\)")


def call(fn, *args, default=None, **kwargs):
    """Werkzeug aufrufen, Fehler als verständlichen Satz zeigen statt als Traceback."""
    try:
        return fn(*args, **kwargs)
    except Exception as exc:
        st.error(t("call_failed"))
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


bundle_title = graph.bundle_title   # eine Quelle für Bundle-Namen (AI, SAP, Commercial Models)


def fmt_date(value) -> str:
    try:
        return datetime.fromisoformat(str(value)[:10]).strftime("%d.%m.%Y")
    except ValueError:
        return t("unknown")


def key_of(value: str) -> str:
    return re.sub(r"[^A-Za-z0-9_-]+", "-", value)


def parse_items(markdown: str) -> list[tuple[str, str, str]]:
    """(Titel, uid, Typ) aus der Textausgabe der Werkzeuge."""
    return [(title, uid, (typ or "").strip()) for title, uid, typ in UID_RE.findall(markdown or "")]


def persona_label(p: dict) -> str:
    teams = ", ".join(bundle_title(x) for x in (p.get("teams") or [])) or t("no_team")
    return f"{p.get('name', '?')} · {teams}"


# ---------------------------------------------------------------- Sitzung
personas = access.personas()
sess = session.load()


def pick_persona(pid: str) -> None:
    st.session_state["persona_pick"] = pid
    on_persona_change()


def on_persona_change() -> None:
    """Wechsel = neue session_id, leere Auswahl, leerer Chat."""
    pick = st.session_state.get("persona_pick")
    if pick and chat.any_running():
        st.session_state["persona_pick"] = session.load().get("persona")
        st.toast(t("wait_for_answer"))
        return
    if pick:
        keep = session.load().get("model")   # Modellwahl gilt über den Persona-Wechsel hinweg
        session.start(pick)
        if keep:
            runner.set_chosen(keep)
        for k in [k for k in st.session_state if k.startswith(("chat_", "pv_", "q_", "g_", "_last_view"))]:
            del st.session_state[k]
        st.toast(t("session_started", name=personas[pick]["name"]))


def set_connected(bid: str, on: bool) -> None:
    before = set(session.load().get("selected", []))
    after = set((session.set_selected_ui(sorted(before | {bid})) if on else session.disconnect(bid))["selected"])
    for gone in sorted(before - after - {bid}):   # nur ein Kunde gleichzeitig: anderer Kunde wurde getrennt
        st.toast(t("account_swapped", old=bundle_title(gone), new=bundle_title(bid)), icon=":material/swap_horiz:")
    if on and bid.startswith("account/"):   # Kunde gewählt → als Nächstes passende Portfolio-Bundles zeigen
        st.session_state["_open_group"] = "portfolio"


# ---------------------------------------------------------------- Nebenansicht (gefiltert)
def push_view(uid: str) -> None:
    st.session_state.viewer.append(uid)


def pop_view() -> None:
    if len(st.session_state.viewer) > 1:
        st.session_state.viewer.pop()


@st.dialog(t("read_concept"), width="large", position="right")
def concept_view() -> None:
    stack = st.session_state.get("viewer") or []
    if not stack:
        return
    uid = stack[-1]
    if len(stack) > 1:
        st.button(t("back"), on_click=pop_view, key=f"back_{len(stack)}")
    text = call(tools.open_concept, uid, default=tools.NOT_AVAILABLE)
    if text.startswith("#"):
        # relative Links funktionieren im Browser nicht → als Text, unten zum Folgen
        st.markdown(MD_LINK_RE.sub(r"\1", text))
    else:
        st.info(text)
        return
    links = call(tools.follow_links, uid, default="") or ""
    out_part, _, in_part = links.partition("### Wird verlinkt von")
    for label, part in ((t("links_out"), out_part), (t("links_in"), in_part)):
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
def b64(name: str) -> str:
    try:
        return base64.b64encode((LOGO_DIR / name).read_bytes()).decode("ascii")
    except OSError:
        return ""


def logo_html(height: int) -> str:
    """Logo: helle oder dunkle Variante je nach gewähltem Theme."""
    img = b64("openbrain-logo-dark-web.png" if IS_DARK else "openbrain-logo-transparent-web.png")
    if not img:
        return f'<div class="kb-brand" style="font-size:{height // 2}px">OpenBrain</div>'
    return (f'<div class="kb-logo"><img src="data:image/png;base64,{img}" '
            f'alt="OpenBrain by Cumulus Cloud Consulting" style="height:{height}px"></div>')


MARK = LOGO_DIR / "openbrain-mark-256.png"
BOT_AVATAR = str(MARK) if MARK.exists() else ":material/neurology:"


def login(pid: str) -> None:
    st.session_state["persona_pick"] = pid
    on_persona_change()


def go(view: str) -> None:
    st.session_state["view"] = view


if not personas:
    st.warning(t("no_personas"))
    st.stop()
if platform.errors:
    st.warning(t("registry_hints") + "; ".join(platform.errors))

# ---------------------------------------------------------------- Anmeldeseite (noch keine Persona)
if sess.get("persona") not in personas:
    with st.container(horizontal=True, horizontal_alignment="right"):
        settings()
    steps = "".join(f"<div><span>{n}</span><b>{t(f'step{n}_t')}</b><p>{t(f'step{n}_p')}</p></div>" for n in (1, 2, 3))
    st.markdown(f'''<div class="kb-hero">{logo_html(112)}
<h1>{t("hero_title")}</h1>
<p>{t("hero_text")}</p></div>
<div class="kb-steps">{steps}</div>
<p class="kb-col-title kb-center">{t("who_are_you")}</p>''', unsafe_allow_html=True)
    _, mid, _ = st.columns([1, 3, 1])
    with mid:
        cols = st.columns(min(len(personas), 4))
        for n, (pid, p) in enumerate(personas.items()):
            with cols[n % len(cols)].container(key=f"persona-{key_of(pid)}"):
                st.markdown(f'<div class="kb-persona"><b>{esc(p.get("name"))}</b>'
                            f'<span class="kb-meta">{esc(p.get("role"))}</span></div>', unsafe_allow_html=True)
                st.button(t("login"), key=f"login_{pid}", on_click=login, args=(pid,), width="stretch")
    st.stop()

# ---------------------------------------------------------------- Kopfzeile: Logo | Navigation | Persona + Zahnrad
VIEWS = ["home", "sources", "graph", "proposal", "access"]
head_l, head_m, head_r = st.columns([1, 1.6, 1], vertical_alignment="center")
with head_l, st.container(key="kb-logo"):
    st.markdown(logo_html(40), unsafe_allow_html=True)
    # unsichtbarer Button über dem Logo: Klick führt immer zur Startseite
    st.button(t("nav_home"), key="logo_home", type="tertiary", on_click=go, args=("home",))
with head_m, st.container(horizontal=True, horizontal_alignment="center", key="kb-nav-wrap"):
    st.segmented_control("Navigation", VIEWS, format_func=lambda v: t(f"nav_{v}"), default="home", required=True,
                         key="view", bind="query-params", label_visibility="collapsed")
with head_r, st.container(horizontal=True, horizontal_alignment="right", vertical_alignment="center",
                          gap="small", key="kb-head-right"):
    ids = list(personas)
    current = sess.get("persona") if sess.get("persona") in personas else None
    me = personas.get(current or "", {})
    # Auswahlmenü statt Suchfeld: Personas nur anklicken, nicht tippen
    busy_any = any(runner.is_running(k) for k in list(runner.RUNS)) or chat.any_running()
    with st.popover(persona_label(me) if me else t("pick_persona"), icon=":material/person:", width=270,
                    key="kb-persona-menu", disabled=busy_any,
                    help=f'{t("signed_in_as")}: {me.get("name", "")} · {me.get("role", "")}' if me else None):
        for pid in ids:
            st.button(persona_label(personas[pid]), key=f"pick_{pid}", width="stretch",
                      type="primary" if pid == current else "tertiary", disabled=pid == current,
                      on_click=pick_persona, args=(pid,))
    if current:
        with st.popover("", icon=":material/visibility:", help=t("what_can_i_see"), key="kb-rechte"):
            st.markdown(f'<p class="kb-pop-title">{t("what_can_i_see")}</p>', unsafe_allow_html=True)
            try:
                rechte.render(platform, current, me)
            except Exception as exc:  # darf die Kopfzeile nie mitreißen
                st.error(f"{type(exc).__name__}: {exc}")
    settings()
sess = session.load()
view = st.session_state.get("view") or "home"
view = view if view in VIEWS else "home"

sid = sess.get("session_id") or "-"
selected = sess.get("selected", [])
me = personas[sess["persona"]]
out_dir = OUT_ROOT / safe_name(sess["persona"])   # Persona nur aus session.json, nie aus einem Parameter
cid = chat.active_id(out_dir, sess)               # offener Chat der Persona (ui/chat.py)
# Tokenvorhersage: sichtbarer Wissensumfang je Bundle für diese Persona (ui/tokens.py)
KNOW = call(tokens.knowledge, platform, sess["persona"], access.can_read, default={}) or {}
out_rel = out_dir.relative_to(REPO_DIR).as_posix()
run_key = out_rel
ARTIFACTS = [(code, t(f"art_{code}"), fname, t(f"art_{code}_h")) for code, fname in
             (("A", "A-praesentation.html"), ("B", "B-bid-note.md"), ("C", "C-quellenkarte.md"),
              ("D", "D-denkschritte.md"))]
st.markdown('<div class="kb-divider"></div>', unsafe_allow_html=True)


def access_numbers() -> tuple[list[dict], int, list[str]]:
    entries = call(access.read_log, sess.get("session_id"), default=[]) or []
    allowed = sum(e.get("decision") == "allowed" for e in entries)
    used = sorted({str(e.get("concept", "")).split(":", 1)[0] for e in entries
                   if e.get("decision") == "allowed" and ":" in str(e.get("concept", ""))})
    return entries, allowed, used


# ---------------------------------------------------------------- Tokenvorhersage
def run_meta() -> dict:
    """Was ein Lauf mitbekommt, damit er danach nachgemessen werden kann."""
    return {"persona": sess["persona"], "bundles": list(selected), "knowledge": sum(KNOW.get(b, 0) for b in selected)}


def forecast(task: str, knowledge: int) -> dict | None:
    try:
        return tokens.predict(task, knowledge, runner.model())
    except Exception:
        return None


def forecast_line(f: dict, with_dur: bool = True) -> str:
    lg = lang()
    dur = t("fc_dur", m=max(1, round(f["seconds"] / 60))) if with_dur and f["seconds"] >= 60 else ""
    return t("fc_line", tok=tokens.fmt(f["tokens"], lg), lo=tokens.fmt(f["lo"], lg), hi=tokens.fmt(f["hi"], lg),
             usd=tokens.fmt_usd(f["cost"], lg), dur=dur)


def forecast_box() -> None:
    """Vorhersage für die aktuelle Auswahl + Tabelle „wie viele Bundles → wie viel“."""
    kn = sum(KNOW.get(b, 0) for b in selected)
    fc = {task: forecast(task, kn) for task in tokens.TASKS}
    help_n = sum(f["n"] for f in fc.values() if f)
    title = f'<p class="kb-col-title">{t("fc_title")}</p>'
    if not selected:
        st.markdown(title + f'<div class="kb-fc kb-meta">{t("fc_pick")}</div>', unsafe_allow_html=True)
    elif not any(fc.values()):
        st.markdown(title + f'<div class="kb-fc kb-meta">{t("fc_none")}</div>', unsafe_allow_html=True)
    else:
        rows = "".join(f'<div class="kb-fc-row"><span>{t(label)}</span><span>{forecast_line(f)}</span></div>'
                       for label, f in (("fc_offer", fc["angebot"]), ("fc_question", fc["frage"])) if f)
        note = t("fc_help", n=help_n) + ("" if all(f["same_model"] for f in fc.values() if f) else t("fc_other_model"))
        st.markdown(title + f'<div class="kb-fc" title="{esc(note)}">{rows}<div class="kb-meta">'
                    f'{t("fc_basis", n=len(selected), kn=tokens.fmt(kn, lang()))}</div></div>', unsafe_allow_html=True)

def samples_exist() -> bool:
    try:
        return bool(tokens.samples())
    except Exception:
        return False


# ---------------------------------------------------------------- Start: Chat mit dem Agenten + Kacheln
def step_text(step) -> str:
    """Werkzeugaufruf des Agenten (aus ui/chat.py: (werkzeug, eingabe, status)) als verständlicher Satz."""
    tool, arg = step[0], step[1]
    label = t(f"step_{tool}")
    label = tool if label.startswith("step_") else label
    return f"{esc(label)} <b>{esc(arg)}</b>" if arg else esc(label)


def ask(question: str) -> None:
    """Callback: Frage an OpenCode schicken (Jonas Chat in ui/chat.py; nur aus Klick/Absenden, nie aus einem Rerun)."""
    question = (question or "").strip()
    if not question:
        return
    # Chatfeld ist immer bedienbar; was fehlt, wird beim Absenden als Warnung gezeigt
    if not runner.available():
        st.session_state["_chat_warn"] = [t("ask_no_opencode")]
        return
    no_bundle = not session.load().get("selected")
    no_input = not call(session.input_file, default=None)
    # genau eine Meldung, die nur nennt, was wirklich fehlt
    warn = ("warn_no_both" if no_bundle and no_input else "warn_no_bundle" if no_bundle
            else "warn_no_input" if no_input else "")
    if warn:
        st.session_state["_chat_warn"] = [t(warn)]
    if no_bundle:   # ohne Bundle kann OpenBrain nichts belegen → Frage nicht abschicken
        return
    err = chat.ask(out_dir, cid, question, run_meta(), lang())
    if err:
        st.session_state["_chat_err"] = err


def on_chat_submit() -> None:
    ask(st.session_state.get(f"chat_in_{cid}") or "")


def render_answer(n: int, turn: dict) -> None:
    with st.chat_message("assistant", avatar=BOT_AVATAR):
        if turn.get("answer"):
            st.markdown(MD_LINK_RE.sub(r"\1", turn["answer"]))
        if turn.get("status") == "failed":
            st.markdown(f'<div class="kb-answer-err">{t("chat_error")}</div>', unsafe_allow_html=True)
            st.caption(str(turn.get("error") or "")[:400])
        uids = chat.cited(turn.get("answer", ""))
        if uids:
            with st.container(horizontal=True, gap="small", key=f"kb-src-{n}"):
                for k, uid in enumerate(uids[:10]):
                    if st.button(uid.split(":", 1)[-1].split("/")[-1].replace("-", " "), key=f"src_{n}_{k}",
                                 help=uid, icon=":material/description:"):
                        open_view(uid)
        steps = turn.get("steps") or []
        if steps:
            with st.expander(t("steps_title", n=len(steps), s=turn.get("seconds", 0)), key=f"exp_steps_{cid}_{n}"):
                st.markdown("".join(f'<div class="kb-step done">{step_text(s)}</div>' for s in steps),
                            unsafe_allow_html=True)


@st.fragment(run_every=1.5)
def chat_live() -> None:
    """Laufende Frage: Denk-Animation, Schritte und Zwischentext des Agenten, live."""
    turns, finished = chat.refresh(out_dir, cid)
    if finished:
        st.rerun(scope="app")   # fertige Antwort + Zugriffszahlen anzeigen
    for turn in (x for x in turns if x.get("status") == "running"):
        with st.chat_message("assistant", avatar=BOT_AVATAR):
            steps = (turn.get("steps") or [])[-5:]
            st.markdown(f'<div class="kb-thinking"><span class="kb-dots"><i></i><i></i><i></i></span>'
                        f'{t("thinking")} · {turn.get("seconds", 0)} s</div>'
                        + "".join(f'<div class="kb-step">{step_text(x)}</div>' for x in steps),
                        unsafe_allow_html=True)
            if turn.get("answer"):
                st.markdown(MD_LINK_RE.sub(r"\1", turn["answer"]))
            st.button(t("stop"), key="chat_stop", on_click=chat.stop, args=(out_dir, cid), type="tertiary",
                      icon=":material/stop_circle:")


def view_home() -> None:
    """Wie NotebookLM: links das Chat-Panel, rechts das Studio-Panel mit Werkzeug-Kacheln und Ergebnissen."""
    col_chat, col_studio = st.columns([2.3, 1], gap="medium")
    with col_chat, st.container(key="kb-panel-chat"):
        chat_panel()
    with col_studio, st.container(key="kb-panel-studio"):
        studio_panel()


def input_bar(where: str) -> str | None:
    """Zeile „Aktive Ausschreibung: <name> · entfernen“. Rückgabe: Dateiname oder None."""
    f = call(session.input_file, default=None)
    if not f:
        return None
    with st.container(horizontal=True, horizontal_alignment="center", vertical_alignment="center",
                      gap="small", key=f"kb-input-{where}"):
        st.markdown(f'<span class="kb-meta">{t("active_input")} <b>{esc(f.name.split("-", 1)[-1])}</b></span>',
                    unsafe_allow_html=True)
        st.button(t("remove_input"), key=f"input_clear_{where}", type="tertiary", on_click=session.clear_input)
    return f.name


def set_chat(new_cid: str) -> None:
    """Chat öffnen bzw. neuen beginnen: nur gültige Namen, nur im Ordner der aktiven Persona."""
    if chat.any_running():
        st.toast(t("wait_for_answer"))
        return
    data = session.load()
    if data.get("persona") not in personas or not chat.valid_id(new_cid):
        st.toast(t("hist_not_found"))
        return
    data["chat"] = new_cid
    session.save(data)


def new_chat() -> None:
    """„Neuer Chat“: alter Verlauf bleibt als Datei liegen (in „Frühere Chats“), neuer beginnt leer."""
    set_chat(chat.new_id(session.load().get("session_id") or sid))


def open_chat(old_cid: str) -> None:
    if not chat.valid_id(old_cid) or not (out_dir / "chat" / f"{old_cid}.json").is_file():
        st.toast(t("hist_not_found"))
        return
    set_chat(old_cid)


def delete_chat(old_cid: str) -> None:
    if chat.any_running():
        st.toast(t("wait_for_answer"))
        return
    if not chat.delete(out_dir, old_cid):
        st.toast(t("hist_delete_failed"))
        return
    st.toast(t("hist_deleted"))
    if old_cid == cid:
        new_chat()


def chat_history_menu(busy: bool) -> None:
    """Popover „Frühere Chats“: nur Chats der angemeldeten Persona, öffnen und löschen."""
    items = call(chat.history, out_dir, default=[]) or []
    with st.popover(t("hist_title"), icon=":material/history:", key="kb-chat-hist", help=t("hist_note")):
        if busy:
            st.caption(t("wait_for_answer"))
        if not items:
            st.markdown(f'<div class="kb-meta">{t("hist_empty")}</div>', unsafe_allow_html=True)
        for n, it in enumerate(items[:40]):
            is_open = it["id"] == cid
            meta = t("hist_meta_one" if it["questions"] == 1 else "hist_meta", date=f"{it['ts']:%d.%m. %H:%M}",
                     n=it["questions"])
            meta += f" · {t('hist_open_now')}" if is_open else ""
            meta += f" · {t('hist_running')}" if it["running"] else ""
            with st.container(horizontal=True, vertical_alignment="center", gap="small",
                              key=f"kb-hist-{'on' if is_open else 'off'}-{n}"):
                with st.container(gap=None):
                    st.button(md_plain(it["title"]) or "…", key=f"hist_open_{n}", type="tertiary",
                              on_click=open_chat, args=(it["id"],), disabled=busy or is_open)
                    st.markdown(f'<div class="kb-meta">{esc(meta)}</div>', unsafe_allow_html=True)
                st.button("", icon=":material/delete:", key=f"hist_del_{n}", type="tertiary",
                          help=t("hist_delete"), on_click=delete_chat, args=(it["id"],),
                          disabled=busy or it["running"])
        st.markdown(f'<div class="kb-meta">{t("hist_note")}</div>', unsafe_allow_html=True)


def md_plain(text: str) -> str:
    """Nutzertext als Button-Beschriftung: Markdown-Zeichen entschärfen."""
    return re.sub(r"([\\`*_\[\]<>#|~$:])", r"\\\1", str(text or ""))


def chip_questions() -> list[str]:
    """Drei Vorschläge passend zu dem, was gerade verbunden und hochgeladen ist (nichts Erfundenes, keine festen Namen)."""
    accounts = [bundle_title(b) for b in selected if b.startswith("account/")]
    portfolios = [b for b in selected if b.startswith("portfolio/")]
    offers = [bundle_title(b) for b in portfolios if b != "portfolio/commercial-models"]
    customer = accounts[0] if accounts else ""
    qs = []
    if call(session.input_file, default=None):
        qs += [t("chipq_tender_cover"), t("chipq_tender_risks")]
    if customer:
        qs.append(t("chipq_usps", c=customer))
        if offers:
            qs.append(t("chipq_refs_for", p=offers[0], c=customer))
        qs += [t("chipq_contacts", c=customer), t("chipq_risks", c=customer)]
        if "portfolio/commercial-models" in portfolios:
            qs.append(t("chipq_pricing", c=customer))
    elif offers:
        qs += [t("chipq_offer", p=offers[0]), t("chipq_refs", p=offers[0])]
        if len(offers) > 1:
            qs.append(t("chipq_combine", a=offers[0], b=offers[1]))
    if "portfolio/commercial-models" in portfolios and not customer:
        qs.append(t("chipq_pricing_general"))
    qs += [t("chipq_fallback_1"), t("chipq_fallback_2"), t("chipq_fallback_3")]
    out = []
    for q in qs:   # Reihenfolge = Wichtigkeit, doppelte raus
        if q not in out:
            out.append(q)
    return out[:3]


def chat_panel() -> None:
    turns = chat.load(out_dir, cid)
    busy = chat.any_running() or any(x.get("status") == "running" for x in turns)
    with st.container(horizontal=True, vertical_alignment="center", key="kb-chat-head"):
        st.markdown(f'<div class="kb-panel-head"><span>{t("chat_title")}</span></div>', unsafe_allow_html=True)
        with st.container(horizontal=True, horizontal_alignment="right", vertical_alignment="center",
                          gap="small", key="kb-chat-actions"):
            chat_history_menu(busy)
            if turns:
                st.button(t("new_chat"), key="chat_new", type="tertiary", icon=":material/edit_square:",
                          on_click=new_chat, disabled=busy)
    _, mid, _ = st.columns([0.08, 1, 0.08])
    with mid:
        if not turns:
            st.markdown(f'<div class="kb-greet"><img src="data:image/png;base64,{b64("openbrain-mark-256.png")}" '
                        f'alt=""><h1>{t("hello", name=esc(me.get("name", "").split()[0]))}</h1>'
                        f'<p>{t("hello_sub")}</p></div>', unsafe_allow_html=True)
        with st.container(key="kb-chat"):
            for n, turn in enumerate(turns):
                with st.container(key=f"kb-user-{n}"):
                    st.markdown(f'<div class="kb-bubble">{esc(turn.get("q"))}</div>', unsafe_allow_html=True)
                if turn.get("status") != "running":
                    render_answer(n, turn)
            chat_live()

        err = st.session_state.pop("_chat_err", None)
        if err:
            st.error(err)
        with st.container(key="kb-ask"):
            st.chat_input(t("ask_ph"), key=f"chat_in_{cid}", on_submit=on_chat_submit, disabled=busy)
        model_chip()
        for w in st.session_state.pop("_chat_warn", None) or []:
            st.warning(w, icon=":material/warning:")
        if not turns:
            with st.container(horizontal=True, horizontal_alignment="center", gap="small", key="kb-chips"):
                for k, q in enumerate(chip_questions()):
                    st.button(q, key=f"chip_{k}", on_click=ask, args=(q,))
        # Aktive Ausschreibung (liest der Agent über read_input) oder Upload direkt hier
        if not input_bar("chat"):
            with st.container(key="kb-attach"):
                st.markdown(f'<p class="kb-attach-title">{t("attach_input")}</p>', unsafe_allow_html=True)
                up = st.file_uploader(t("file_label"), type=["md", "txt"], key=f"chat_attach_{sid}",
                                      label_visibility="collapsed")
                if up:
                    with st.container(horizontal=True, horizontal_alignment="center"):
                        if st.button(t("provide"), key="chat_attach_save", type="primary"):
                            try:
                                session.set_input(up.name, up.getvalue().decode("utf-8", errors="replace"))
                                st.rerun()
                            except Exception as exc:
                                st.error(t("save_failed", err=exc))
        # Was gerade verbunden ist – der Agent sieht nur das
        names = " · ".join(bundle_title(b) for b in selected) or t("none_connected")
        with st.container(horizontal=True, horizontal_alignment="center", vertical_alignment="center",
                          gap="small", key="kb-connected"):
            st.markdown(f'<span class="kb-meta">{t("connected_now")} <b>{esc(names)}</b></span>',
                        unsafe_allow_html=True)
            st.button(t("change_sources"), key="go_sources_inline", type="tertiary", on_click=go, args=("sources",))
        if runner.available() and selected:
            f = forecast("frage", run_meta()["knowledge"])
            extra = f" · {t('fc_question')}: {forecast_line(f, with_dur=False)}" if f else ""
            st.markdown(f'<div class="kb-meta kb-center-text">{t("chat_cost", model=esc(runner.model_label()))}'
                        f'{extra}</div>', unsafe_allow_html=True)


# Werkzeug-Kacheln im Studio: Bereich, Symbol, Farbklasse (Farben stehen in style.css)
TOOLS = [("sources", ":material/library_books:", "blue"), ("graph", ":material/hub:", "purple"),
         ("proposal", ":material/slideshow:", "pink"), ("access", ":material/verified_user:", "green")]
ART_ICON = {"A": ("slideshow", "pink"), "B": ("description", "blue"), "C": ("account_tree", "purple"),
            "D": ("psychology", "yellow")}


def studio_panel() -> None:
    st.markdown(f'<div class="kb-panel-head"><span>{t("studio")}</span></div>', unsafe_allow_html=True)
    infos = call(tools.list_bundles, default=[]) or []
    done = sum((out_dir / a[2]).exists() for a in ARTIFACTS)
    _, allowed, _ = access_numbers()
    badge = {"sources": f"{len(selected)}/{len(infos)}", "proposal": f"{done}/{len(ARTIFACTS)}",
             "access": str(allowed)}
    for row in (TOOLS[:2], TOOLS[2:]):
        cols = st.columns(2, gap="small")
        for col, (v, icon, color) in zip(cols, row):
            with col, st.container(key=f"tool-{color}-{v}"):
                st.button(t(f"nav_{v}"), key=f"tool_btn_{v}", icon=icon, on_click=go, args=(v,), width="stretch")
                if v in badge:   # Wissensnetz ohne Abzeichen
                    st.markdown(f'<span class="kb-badge">{esc(badge[v])}</span>', unsafe_allow_html=True)

    cur = call(angebote.current, out_dir, default=None)
    st.markdown(f'<p class="kb-col-title">{t("results_title")}</p>'
                + (f'<p class="kb-offer-name">{esc(cur["name"])}</p>' if cur else ""), unsafe_allow_html=True)
    rows = [(code, label, fname, hint) for code, label, fname, hint in ARTIFACTS if (out_dir / fname).exists()]
    if not rows:
        st.markdown(f'<div class="kb-empty">{t("results_empty")}</div>', unsafe_allow_html=True)
    for code, label, fname, hint in rows:
        icon, color = ART_ICON[code]
        when = datetime.fromtimestamp((out_dir / fname).stat().st_mtime)
        with st.container(key=f"res-{code}"):
            st.markdown(f'<div class="kb-row"><span class="kb-row-ic {color}"><span class="kb-ms">{icon}</span></span>'
                        f'<div><b>{esc(label)}</b><em>{esc(hint)} · {t("created_at", t=f"{when:%d.%m. %H:%M}")}</em>'
                        f'</div><span class="kb-ms kb-kebab">more_vert</span></div>', unsafe_allow_html=True)
            if st.button(label, key=f"res_btn_{code}"):
                artifact_view(code)


# ---------------------------------------------------------------- Bundles
def view_sources() -> None:
    col_find, col_list = st.columns([1, 1.25], gap="large")
    with col_find, st.container(key="kb-panel-find"):
        st.markdown(f'<p class="kb-col-title">{t("sources")}</p>', unsafe_allow_html=True)
        topic = st.text_input(t("topic"), key=f"q_topic_{sid}", label_visibility="collapsed",
                              placeholder=t("topic_ph"))
        if topic.strip():
            with st.spinner(t("searching")):
                sugg = call(tools.suggest_bundles, topic, default=[]) or []
            if not sugg:
                st.markdown(f'<div class="kb-empty">{t("no_match")}</div>', unsafe_allow_html=True)
            else:
                open_ids = [s["bundle"] for s in sugg if not s["connected"]]
                if open_ids:
                    st.button(t("connect_all", n=len(open_ids)) if len(open_ids) > 1 else t("connect_one"),
                              width="stretch", on_click=session.set_selected_ui, args=(selected + open_ids,))
                for s in sugg:
                    # gleiche Karte wie bei den Bundles: ganze Fläche klickbar, Häkchen = verbunden
                    with st.container(key=f"card-on-sg-{key_of(s['bundle'])}"):
                        st.checkbox(f"**{bundle_title(s['bundle'])}**", value=s["connected"],
                                    key=f"sg_{sid}_{s['bundle']}_{s['connected']}", on_change=set_connected,
                                    args=(s["bundle"], not s["connected"]))
                        st.markdown(f"<div class='kb-meta'>{t('hits_meta', n=s['hits'], ex=esc(' · '.join(s['examples'][:2])))}"
                                    f"</div>", unsafe_allow_html=True)
            if selected:
                hits = parse_items(call(tools.search, topic, None, 6, default="") or "")
                if hits:
                    with st.expander(f'{t("hits_title")} ({len(hits)})', key=f"exp_hits_{sid}"):
                        for n, (title, uid, typ) in enumerate(hits):
                            if st.button(title, key=f"hit_{n}_{uid}", width="stretch", type="tertiary",
                                         help=f"{uid} · {typ}"):
                                open_view(uid)
        else:
            st.markdown(f'<div class="kb-empty">{t("step1_p")}</div>', unsafe_allow_html=True)
        with st.expander(t("more_options"), key="exp_more_src"):
            cid = st.text_input(t("open_by_id"), key=f"pv_id_{sid}", placeholder=t("id_ph"))
            if st.button(t("open"), disabled=not cid.strip(), key="pv_open"):
                open_view(cid.strip())

    with col_list, st.container(key="kb-panel-list"):
        infos = call(tools.list_bundles, default=[]) or []
        st.markdown(f'<p class="kb-col-title">{t("bundles_title")}</p>'
                    f'<p class="kb-count">{t("count", n=len(selected), total=len(infos))}</p>', unsafe_allow_html=True)
        forecast_box()
        groups: dict[str, list] = {}
        for i in infos:
            groups.setdefault(i["kind"], []).append(i)
        open_group = st.session_state.pop("_open_group", None)
        if open_group in groups:   # vor dem Anlegen des Ausklappers setzen, sonst greift es nicht
            st.session_state[f"exp_group_{open_group}"] = True
        if "portfolio" in groups:   # Portfolio-Bundles bleiben immer ausgeklappt
            st.session_state["exp_group_portfolio"] = True
        for g, (kind, items) in enumerate(groups.items()):
            label = t(f"kind_{kind}")
            label = label if not label.startswith("kind_") else kind.title()
            n_on = sum(i["connected"] for i in items)
            # Ausklappbar; Zustand bleibt per key erhalten, auch wenn sich die Zahl im Titel ändert
            group = st.expander(f'{label} · {t("group_meta", n=n_on, total=len(items))}', expanded=g == 0 or kind == "portfolio",
                                key=f"exp_group_{kind}", on_change="rerun")
            for i in items:
                # ganze Karte ist klickbar (CSS legt das Checkbox-Label über die Karte)
                with group, st.container(key=f"card-{'on' if i['visible_concepts'] else 'off'}-{key_of(i['id'])}"):
                    lv = i["your_access"]
                    access_txt = (t("all_visible") if len(lv) == 3 else t("no_access") if not lv
                                  else t("partly_visible", n=i["visible_concepts"], lv=", ".join(lv)))
                    # Key mit Status: sonst überschreibt ein alter Widget-Wert die Auswahl aus session.json
                    on = st.checkbox(f"**{bundle_title(i['id'])}**", value=i["connected"],
                                     key=f"tg_{sid}_{i['id']}_{i['connected']}", disabled=not i["visible_concepts"])
                    if on != i["connected"]:
                        set_connected(i["id"], on)
                        st.rerun()
                    desc = i.get("description") or t("no_desc")
                    tip = t("card_tip", team=i.get("team") or t("team_unknown"), date=fmt_date(i.get("updated")))
                    # Was dieses Bundle zusätzlich kostet (Grundlast des Skills zählt nicht doppelt)
                    rest = sum(KNOW.get(b, 0) for b in selected if b != i["id"])
                    f1, f0 = forecast("angebot", rest + KNOW.get(i["id"], 0)), forecast("angebot", rest)
                    add = (f1["tokens"] - (f0["tokens"] if f0 else 0)) if f1 and i["visible_concepts"] else 0
                    fc_txt = f' · {t("fc_card", tok=tokens.fmt(add, lang()))}' if add > 0 else ""
                    st.markdown(f'<div class="kb-desc" title="{esc(i.get("access_reason"))}">{esc(desc)}</div>'
                                f'<div class="kb-meta" title="{esc(tip)}">'
                                f'{t("card_meta_short", n=i["concepts"], acc=access_txt)}{fc_txt}</div>',
                                unsafe_allow_html=True)
        if open_group in groups:
            scroll_to(f"st-key-exp_group_{open_group}")


def scroll_to(css_class: str) -> None:
    """Ausklapper öffnen (falls zu) und sanft hinscrollen. Fester Klassenname aus dem Code, keine Nutzereingabe.
    Öffnen per Klick, weil ein schon angezeigter Ausklapper einen neuen Wert aus Python nicht übernimmt."""
    if not re.fullmatch(r"[A-Za-z0-9_-]+", css_class):
        return
    nonce = datetime.now().strftime("%H%M%S%f")   # neues HTML → Skript läuft bei jedem Aufruf erneut
    st.html(f"""<script data-n="{nonce}">
(function () {{
  let tries = 0;
  const go = () => {{
    const el = window.parent.document.querySelector(".{css_class}") || document.querySelector(".{css_class}");
    if (el) {{
      const d = el.querySelector("details");
      if (d && !d.open) d.querySelector("summary").click();
      setTimeout(() => el.scrollIntoView({{ behavior: "smooth", block: "start" }}), 150);
    }}
    else if (tries++ < 20) setTimeout(go, 100);
  }};
  setTimeout(go, 250);
}})();
</script>""", unsafe_allow_javascript=True)


# ---------------------------------------------------------------- Angebot: Eingabe + Studio
@st.fragment(run_every=3)
def run_status() -> None:
    """Fortschritt eines Agent-Laufs; lädt die Seite neu, sobald er fertig ist."""
    stat = runner.status(run_key)
    if not stat:
        return
    flag = f"run_seen_done_{run_key}"
    if stat["running"]:
        st.session_state[flag] = False
        st.info(t("running", t=f"{stat['seconds'] // 60}:{stat['seconds'] % 60:02d}"))
        st.button(t("cancel"), key="run_stop", on_click=runner.stop, args=(run_key,))
    elif stat["returncode"] == 0:
        st.success(t("done", t=f"{stat['seconds'] // 60}:{stat['seconds'] % 60:02d}"))
        m, pred = stat.get("tokens"), st.session_state.get(f"fc_pred_{run_key}")
        if m:
            st.markdown(f'<div class="kb-meta">{t("fc_measured", tok=tokens.fmt(m["total"], lang()), usd=tokens.fmt_usd(m["cost"], lang()), pred=tokens.fmt(pred, lang()) if pred else "–")}</div>',
                        unsafe_allow_html=True)
    else:
        st.warning(t("ended", code=stat["returncode"]))
    with st.expander(t("agent_log")):
        st.code(stat["tail"] or t("no_output"), language=None)
    if not stat["running"] and not st.session_state.get(flag):
        st.session_state[flag] = True
        st.rerun(scope="app")  # Studio zeigt die neuen Dateien


@st.dialog(t("result"), width="large")
def artifact_view(code: str) -> None:
    _, label, fname, _ = next(a for a in ARTIFACTS if a[0] == code)
    path = out_dir / fname
    try:
        content = path.read_text(encoding="utf-8", errors="replace")
    except OSError:
        st.info(t("file_missing"))
        return
    st.markdown(f"#### {code} · {label}")
    st.caption(f"{out_rel}/{fname} · " + t("created_at", t=f"{datetime.fromtimestamp(path.stat().st_mtime):%d.%m. %H:%M}"))
    st.download_button(t("download"), content, file_name=fname, key=f"dl_{code}",
                       mime="text/html" if fname.endswith(".html") else "text/markdown")
    if fname.endswith(".html"):
        # data:-URL = eigener, isolierter Ursprung: Agenten-HTML kommt nicht an die App heran
        data = base64.b64encode(content.encode("utf-8")).decode("ascii")
        st.iframe(f"data:text/html;charset=utf-8;base64,{data}", height=720)
    else:
        st.markdown(content)


# ---------------------------------------------------------------- Angebote: benennen, archivieren, löschen
def offer_name_from_input(fname: str | None) -> str:
    """Startname eines neuen Angebots aus der Ausschreibung, z. B. „165255-ferrostahl-rfp.md“ → „Ferrostahl Rfp“."""
    stem = Path(str(fname or "")).stem.split("-", 1)[-1].replace("-", " ").replace("_", " ").strip()
    return stem.title() if stem and stem.lower() != "eingabe" else ""


def offer_do(fn, ok_key: str, *args, icon: str = ":material/check:") -> None:
    """Callback: Dateiaktion ausführen und verständlich melden (nie ein Traceback)."""
    try:
        res = fn(out_dir, *args)
        st.toast(t(ok_key, name=res or ""), icon=icon)
    except Exception as exc:
        st.toast(t("offer_failed", err=exc), icon=":material/error:")


def offer_edit(on: bool) -> None:
    st.session_state["offer_editing"] = on
    st.session_state.pop("offer_name_in", None)   # Feld startet immer mit dem aktuellen Namen


def offer_rename() -> None:
    if not st.session_state.get("offer_editing"):   # Enter und Klick zugleich: nur einmal speichern
        return
    offer_do(angebote.rename, "offer_renamed", st.session_state.get("offer_name_in", ""), icon=":material/edit:")
    offer_edit(False)


def offer_head(busy: bool) -> None:
    """Name des aktuellen Angebots, darunter Umbenennen · Archivieren · Löschen (gelten für A–D zusammen).
    Umbenennen direkt an Ort und Stelle: der Name wird zum Eingabefeld, kein Aufklappmenü."""
    cur = call(angebote.current, out_dir, default=None)
    if not cur:
        return
    if st.session_state.get("offer_editing") and not busy:
        # Formular: Enter oder „Speichern“ speichert; „Abbrechen“ verwirft wirklich (kein Speichern beim Verlassen des Felds)
        with st.form("offer_rename_form", border=False, enter_to_submit=True), \
                st.container(horizontal=True, vertical_alignment="center", gap="small", key="kb-offer-edit"):
            st.text_input(t("offer_name"), value=cur["name"], key="offer_name_in", max_chars=80,
                          label_visibility="collapsed")
            st.form_submit_button(t("save"), key="offer_rename_btn", type="primary", icon=":material/check:",
                                  on_click=offer_rename)
            st.form_submit_button(t("cancel_edit"), key="offer_rename_cancel", type="tertiary",
                                  on_click=offer_edit, args=(False,))
        return
    st.markdown(f'<div class="kb-offer"><b>{esc(cur["name"])}</b><em>'
                f'{t("created_at", t=cur["created"].strftime("%d.%m. %H:%M"))}</em></div>', unsafe_allow_html=True)
    with st.container(horizontal=True, vertical_alignment="center", gap="small", key="kb-offer-actions"):
        st.button(t("offer_rename"), key="offer_edit_btn", icon=":material/edit:", disabled=busy,
                  on_click=offer_edit, args=(True,))
        st.button(t("offer_archive"), key="offer_archive_btn", icon=":material/archive:", disabled=busy,
                  help=t("offer_archive_help"),
                  on_click=offer_do, args=(angebote.archive, "offer_archived"), kwargs={"icon": ":material/archive:"})
        with st.popover(t("offer_delete_short"), icon=":material/delete:", key="kb-offer-delete", disabled=busy):
            st.markdown(f'<div class="kb-meta">{t("offer_delete_q", name=esc(cur["name"]))}</div>',
                        unsafe_allow_html=True)
            st.button(t("offer_delete"), key="offer_delete_btn", type="primary", icon=":material/delete:",
                      width="stretch", on_click=offer_do, args=(angebote.delete_current, "offer_deleted"),
                      kwargs={"icon": ":material/delete:"})


def offer_archive(busy: bool) -> None:
    """Archivierte Angebote: wiederherstellen oder endgültig löschen."""
    items = call(angebote.archived, out_dir, default=[]) or []
    st.markdown(f'<p class="kb-sub-title">{t("offer_archive_title")} · {len(items)}</p>', unsafe_allow_html=True)
    with st.container(key="kb-arch-list"):
        for it in items:
            with st.container(horizontal=True, vertical_alignment="center", gap="small", key=f"kb-arch-{it['id']}"):
                st.markdown(f'<div class="kb-offer"><b>{esc(it["name"])}</b><em>'
                            f'{t("created_at", t=it["created"].strftime("%d.%m. %H:%M"))} · {it["n"]}/4</em></div>',
                            unsafe_allow_html=True)
                st.button(t("offer_restore_short"), key=f"arch_restore_{it['id']}", icon=":material/unarchive:",
                          help=t("offer_restore"), disabled=busy,
                          on_click=offer_do, args=(angebote.restore, "offer_restored", it["id"]),
                          kwargs={"icon": ":material/unarchive:"})
                with st.popover("", icon=":material/delete:", help=t("offer_delete"), key=f"kb-archdel-{it['id']}"):
                    st.markdown(f'<div class="kb-meta">{t("offer_delete_q", name=esc(it["name"]))}</div>',
                                unsafe_allow_html=True)
                    st.button(t("offer_delete"), key=f"arch_del_{it['id']}", type="primary", icon=":material/delete:",
                              on_click=offer_do, args=(angebote.delete_archived, "offer_deleted", it["id"]),
                              kwargs={"icon": ":material/delete:"})


def view_proposal() -> None:
    col_in, col_studio = st.columns([1.3, 1], gap="large")
    with col_in, st.container(key="kb-panel-input"):
        st.markdown(f'<p class="kb-col-title">{t("input_title")}</p>', unsafe_allow_html=True)
        tab_text, tab_file = st.tabs([t("tab_text"), t("tab_file")], key=f"tabs_in_{sid}")
        with tab_text:
            text = st.text_area(t("text_label"), key=f"chat_text_{sid}", height=220, placeholder=t("text_ph"),
                                label_visibility="collapsed")
        with tab_file:
            up = st.file_uploader(t("file_label"), type=["md", "txt"], key=f"chat_up_{sid}",
                                  label_visibility="collapsed")
        if st.button(t("provide"), disabled=not (up or text.strip()), key="chat_save"):
            try:
                raw = up.getvalue().decode("utf-8", errors="replace") if up else text
                session.set_input(up.name if up else "eingabe", raw)
            except Exception as exc:
                st.error(t("save_failed", err=exc))
        saved = input_bar("proposal")
        st.markdown(f'<p class="kb-col-title kb-step2">{t("make_title")}</p>', unsafe_allow_html=True)
        missing = ("need_both" if not selected and not saved else "need_bundle" if not selected
                   else "need_input" if not saved else "")
        if missing:
            with st.container(horizontal=True, vertical_alignment="center", gap="small", key="kb-need"):
                st.markdown(f'<span class="kb-meta">{t(missing)}</span>', unsafe_allow_html=True)
                if not selected:
                    st.button(t("change_sources"), key="prop_go_sources", type="tertiary", on_click=go,
                              args=("sources",))
        if saved:
            prompt = t("prompt")
            if runner.available():
                running = runner.is_running(run_key)
                if st.button(t("start_agent"), type="primary", disabled=running or not selected, key="run_start",
                             help=t("start_help", model=runner.model_label())):
                    st.session_state[f"fc_pred_{run_key}"] = (forecast("angebot", run_meta()["knowledge"]) or {}).get("tokens")
                    try:   # altes Angebot geht nicht verloren: es wandert ins Archiv
                        old = angebote.start_new(out_dir, offer_name_from_input(saved))
                        if old:
                            st.toast(t("offer_auto_archived", name=old), icon=":material/archive:")
                    except Exception as exc:
                        st.error(t("offer_failed", err=exc))
                    err = runner.start(run_key, prompt, out_dir, run_meta(), lang())
                    if err:
                        st.error(err)
                    else:
                        st.toast(t("agent_started"))
                st.caption(t("model_caption", model=runner.model_label()))
                f = forecast("angebot", run_meta()["knowledge"]) if selected else None
                if f:
                    st.markdown(f'<div class="kb-meta" title="{esc(t("fc_help", n=f["n"]))}">{t("fc_title")}: '
                                f'{forecast_line(f)}</div>', unsafe_allow_html=True)
            with st.expander(t("manual_start"), key="exp_manual"):
                st.markdown(f'<div class="kb-meta">{t("paste_yourself")}</div>', unsafe_allow_html=True)
                st.code(prompt, language=None)
        run_status()
        offer_archive(runner.is_running(run_key))

    with col_studio, st.container(key="kb-panel-results"):
        st.markdown(f'<p class="kb-col-title">{t("results_title")}</p>', unsafe_allow_html=True)
        offer_head(runner.is_running(run_key))
        any_file = False
        for code, label, fname, hint in ARTIFACTS:
            path = out_dir / fname
            exists = path.exists()
            any_file |= exists
            when = f"{datetime.fromtimestamp(path.stat().st_mtime):%H:%M}" if exists else ""
            with st.container(key=f"art-{'on' if exists else 'off'}-{code}"):
                c1, c2 = st.columns([4, 2], vertical_alignment="center")
                c1.markdown(f'<div class="kb-art"><span class="kb-art-code">{code}</span><div><b>{label}</b><br>'
                            f'<span class="kb-meta">{hint}<br>{t("created_at", t=when) if exists else t("still_open")}</span>'
                            f'</div></div>', unsafe_allow_html=True)
                if exists and c2.button(t("open"), key=f"studio_{code}", type="tertiary", width="stretch"):
                    artifact_view(code)
        if not any_file:
            st.markdown(f'<div class="kb-empty">{t("no_results")}</div>', unsafe_allow_html=True)
        else:
            result = call(check.run, out_dir, platform, sess["persona"], access.can_read, lang(), default=None)
            if result:
                label = {lvl: t(f"flag_{lvl}") for lvl in ("ok", "warn", "fail")}
                n = {lvl: sum(f[0] == lvl for f in result["findings"]) for lvl in label}
                # Fehler sind sofort sichtbar, sonst bleibt die Prüfung zugeklappt
                with st.expander(t("check_summary", **n), expanded=bool(n["fail"]), key="exp_check"):
                    st.markdown("".join(f'<div class="kb-check"><span class="kb-flag {lvl}">{label[lvl]}</span>'
                                        f'{esc(text)}</div>' for lvl, text in result["findings"]), unsafe_allow_html=True)
                    if result["stats"]:
                        st.markdown('<div class="kb-meta">' + " · ".join(f"{v} {esc(k)}" for k, v in result["stats"].items())
                                    + "</div>", unsafe_allow_html=True)


# ---------------------------------------------------------------- Zugriffe
def view_access() -> None:
    entries, allowed, used = access_numbers()
    _, mid, _ = st.columns([0.3, 3, 0.3])
    with mid, st.container(key="kb-panel-access"):
        st.markdown(f'<p class="kb-col-title">{t("access_title")}</p>'
                    f'<p class="kb-meta">{t("access_hint")}</p>', unsafe_allow_html=True)
        cols = st.columns(3)
        for col, num, label in ((cols[0], len(used), t("used_bundles")), (cols[1], allowed, t("allowed")),
                                (cols[2], len(entries) - allowed, t("denied"))):
            with col, st.container(key=f"stat-{label}"):
                st.markdown(f"<div class='kb-num'>{num}</div><div class='kb-label'>{label}</div>",
                            unsafe_allow_html=True)
        if used:
            st.markdown(" ".join(f"<span class='kb-pill muted'>{esc(b)}</span>" for b in used), unsafe_allow_html=True)
        if entries:
            only_denied = st.toggle(t("only_denied"), key=f"pv_denied_{sid}")
            rows = [e for e in reversed(entries) if not only_denied or e.get("decision") == "denied"]
            st.dataframe([{t("col_time"): e.get("ts", "")[11:], t("col_action"): e.get("action"),
                           t("col_concept"): masked(e),
                           t("col_decision"): t("allowed") if e.get("decision") == "allowed" else t("denied"),
                           t("col_reason"): e.get("reason")} for e in rows], hide_index=True, width="stretch",
                         height=420)
            st.download_button(t("export_log"),
                               json.dumps([dict(e, concept=masked(e)) for e in entries], ensure_ascii=False, indent=1),
                               file_name=f"access-log-{sid}-{datetime.now():%H%M}.json", mime="application/json")
        else:
            st.markdown(f'<div class="kb-empty">{t("no_access_yet")}</div>', unsafe_allow_html=True)
        st.markdown(f'<div class="kb-meta">{t("session", sid=sid)}</div>', unsafe_allow_html=True)


# ---------------------------------------------------------------- Wissensnetz
def ask_from_graph(question: str) -> None:
    """Frage aus der Detailansicht des Netzes stellen und zum Chat wechseln."""
    ask(question)
    go("home")


def view_graph() -> None:
    try:
        stamp = f"{access.POLICY_FILE.stat().st_mtime}-{platform.version}"   # Policy oder Bundles geändert → neu
        graph.render(platform, sess["persona"], me, IS_DARK, stamp,
                     ask=ask_from_graph if runner.available() and selected else None,
                     entered=st.session_state.get("_last_view") != "graph")
    except Exception as exc:  # Demo darf nie mit Traceback enden
        st.error(t("call_failed"))
        st.caption(f"Wissensnetz: {type(exc).__name__}: {exc}")


with st.container(key=f"kb-view-{view}"):
    {"home": view_home, "sources": view_sources, "graph": view_graph, "proposal": view_proposal,
     "access": view_access}[view]()
st.session_state["_last_view"] = view
