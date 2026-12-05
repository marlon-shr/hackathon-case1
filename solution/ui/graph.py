"""Wissensnetz: alle Bundles als Netz (Optik wie ein „Second Brain“), Konzepte anklicken, lesen, bearbeiten.

Links das Netz (Canvas-Komponente aus graph_js.js, eigene Physik, keine Bibliothek), rechts die Detailansicht.
Gezeigt wird nur, was die Persona sehen darf (kb.tools.graph); Bearbeiten nur mit Recht aus policy.yaml → edit.
Lesen, Sperren und Speichern laufen über kb.tools: gleiche Prüfung, gleiche Schwärzung, gleiches Protokoll.
"""
from __future__ import annotations

import html
import re
from pathlib import Path

import streamlit as st

from kb import session, tools
from ui.i18n import t

# Farben: nur in style.css (--g1 … --g9 je Bundle, dazu --text, --muted, --panel, --accent, --g-edge).
# Hier wird jedem Bundle nur eine feste Nummer gegeben; die Komponente liest die Farben aus dem CSS.
N_COLORS = 9
LEVEL = {"public": ("level_public", "ok"), "internal": ("level_internal", "warn"), "confidential": ("level_conf", "bad")}
MD_LINK_RE = re.compile(r"\[([^\]]+)\]\((?!https?://)[^)]*\)")
FN_REF_RE = re.compile(r"\[\^[^\]]+\](?!:)")          # Fußnotenverweis im Text
FN_DEF_RE = re.compile(r"^\[\^[^\]]+\]:\s*", re.M)     # Fußnotendefinition am Ende


_CSS = """
.g-wrap { position: relative; width: 100%; border-radius: 20px; overflow: hidden; touch-action: none; }
canvas { display: block; cursor: grab; }
canvas:active { cursor: grabbing; }
.g-tip { position: absolute; left: 0; top: 0; max-width: 260px; padding: 8px 12px; border-radius: 12px;
  pointer-events: none; opacity: 0; transition: opacity 150ms var(--ease);
  background: var(--panel); color: var(--text); box-shadow: var(--card-edge-hover);
  font: 13px/1.4 -apple-system, 'SF Pro Text', Inter, sans-serif; }
.g-tip.on { opacity: 1; transition-duration: 180ms; }
.g-tip b { display: block; font-weight: 600; }
.g-tip span { color: var(--muted); font-size: 12px; }
.g-tools { position: absolute; right: 16px; bottom: 16px; display: flex; flex-direction: column; gap: 8px; }
.g-tools button { display: grid; place-items: center; width: 32px; height: 32px; padding: 0; border: none;
  border-radius: 999px; cursor: pointer; background: var(--panel); color: var(--muted); box-shadow: var(--card-edge);
  transition: color 180ms var(--ease), background-color 180ms var(--ease), transform 120ms var(--ease); }
.g-tools button:hover { color: var(--accent); background: color-mix(in srgb, var(--accent) 12%, var(--panel)); }
.g-tools button:active { transform: scale(0.94); }
.g-tools button:focus-visible { outline: none; box-shadow: 0 0 0 4px color-mix(in srgb, var(--accent) 35%, transparent); }
.g-tools svg { width: 18px; height: 18px; fill: none; stroke: currentColor; stroke-width: 1.8;
  stroke-linecap: round; stroke-linejoin: round; }
@media (prefers-reduced-motion: reduce) { * { transition: none !important; } }
"""

_component = None


def _graph_component():
    """Komponente einmal registrieren (Name muss in der App eindeutig sein)."""
    global _component
    if _component is None:
        js = (Path(__file__).with_name("graph_js.js")).read_text(encoding="utf-8")
        _component = st.components.v2.component("openbrain_wissensnetz", css=_CSS, js=js)
    return _component


def _esc(v) -> str:
    return html.escape(str(v or ""))


ACRONYMS = {"sap"}   # Abkürzungen, die immer groß geschrieben werden


def bundle_title(bid: str) -> str:
    words = bid.split("/", 1)[-1].replace("-", " ").split()
    return " ".join(w.upper() if len(w) <= 2 or w.lower() in ACRONYMS else w.capitalize() for w in words)


def colors(bundle_ids: list[str]) -> dict[str, str]:
    """Bundle → CSS-Farbe (Variable), stabil über alle Personas: Reihenfolge aller registrierten Bundles."""
    return {b: f"var(--g{i % N_COLORS + 1})" for i, b in enumerate(sorted(bundle_ids))}


@st.cache_data(ttl=30, show_spinner=False)
def _cached_graph(persona: str, stamp: str) -> dict:
    return tools.graph()   # stamp = Stand von Policy/Registry: Änderung → neu berechnen


def _select(uid: str) -> None:
    """Auswahl aus der Detailansicht (Link): Netz springt hin."""
    st.session_state["g_sel"] = uid
    st.session_state["g_edit"] = False
    st.session_state["g_focus_n"] = st.session_state.get("g_focus_n", 0) + 1


def _clear() -> None:
    st.session_state["g_sel"] = ""
    st.session_state["g_edit"] = False
    st.session_state.pop("g_read", None)   # erneutes Öffnen wird wieder protokolliert
    st.session_state["g_focus_n"] = st.session_state.get("g_focus_n", 0) + 1   # Netz hebt Markierung auf


# ---------------------------------------------------------------- Seite
def render(platform, persona: str, me: dict, dark: bool, stamp: str, ask=None, entered: bool = False) -> None:
    data = _cached_graph(persona, stamp)
    if entered:   # jedes Öffnen der Seite steht im Protokoll, auch wenn die Berechnung aus dem Cache kommt
        tools.log_graph_view(len(data["nodes"]), data["hidden"])
    nodes, edges = data["nodes"], data["edges"]
    all_bundles = sorted({n["bundle"] for n in nodes})
    col = colors(list(platform.bundles))
    st.session_state.setdefault("g_sel", "")
    st.session_state.setdefault("g_edit", False)

    left, right = st.columns([1.75, 1], gap="medium")
    with left, st.container(key="kb-panel-graph"):
        n_concepts = sum(not n.get("hub") for n in nodes)
        st.markdown(f'<div class="kb-panel-head"><span>{t("graph_title")}</span>'
                    f'<em>{t("graph_meta", n=n_concepts, e=data["links"], h=data["hidden"])}</em></div>',
                    unsafe_allow_html=True)
        with st.container(horizontal=True, vertical_alignment="center", gap="small", key="kb-graph-bar"):
            query = st.text_input(t("graph_search"), key="g_query", placeholder=t("graph_search_ph"),
                                  label_visibility="collapsed", icon=":material/search:")
        picked = st.pills(t("graph_filter"), all_bundles, selection_mode="multi", key="g_filter",
                          format_func=bundle_title, label_visibility="collapsed")
        # Farbpunkte vor den Filter-Pillen: gleiche Farbe wie im Netz
        st.markdown("<style>" + "".join(
            f'.st-key-g_filter button:nth-of-type({i + 1})::before{{background:{col[b]}}}'
            for i, b in enumerate(all_bundles)) + "</style>", unsafe_allow_html=True)

        if picked:   # Filter: nur diese Bundles, Kanten neu nummerieren
            keep = [i for i, n in enumerate(nodes) if n["bundle"] in picked]
            remap = {old: new for new, old in enumerate(keep)}
            nodes = [nodes[i] for i in keep]
            edges = [[remap[a], remap[b]] for a, b in edges if a in remap and b in remap]
        view_nodes = [{**n, "title": bundle_title(n["bundle"]) if n.get("hub") else n["title"]} for n in nodes]
        if not view_nodes:
            st.markdown(f'<div class="kb-empty">{t("graph_empty")}</div>', unsafe_allow_html=True)
        else:
            res = _graph_component()(
                key="kb-graph", height=640, on_picked_change=lambda: None,
                data={"nodes": view_nodes, "edges": edges, "height": 620, "query": query,
                      "sig": f"{persona}|{stamp}|{','.join(picked or [])}|{len(view_nodes)}",
                      "focus": {"uid": st.session_state["g_sel"], "n": st.session_state.get("g_focus_n", 0)},
                      "dark": dark, "colors": {b: c[4:-1] for b, c in col.items()},   # "var(--g1)" → "--g1"
                      "labels": {k: t(f"g_{k}") for k in ("in", "out", "fit", "shake", "bundle", "concept")}})
            uid = getattr(res, "picked", None)
            if uid and uid != st.session_state["g_sel"]:
                st.session_state["g_sel"] = uid
                st.session_state["g_edit"] = False
        st.markdown(f'<div class="kb-meta">{t("graph_hint")}</div>', unsafe_allow_html=True)

    with right, st.container(key="kb-panel-detail"):
        sel = st.session_state["g_sel"]
        if not sel:
            _empty_detail(me, data["hidden"])
        elif sel.endswith(":"):
            _bundle_detail(platform, sel[:-1], col)
        else:
            _concept_detail(sel, col, ask, stamp)


def _empty_detail(me: dict, hidden: int) -> None:
    st.markdown(f'<div class="kb-panel-head"><span>{t("graph_detail")}</span></div>'
                f'<div class="kb-banner"><span class="kb-ms">touch_app</span><p>{t("graph_empty_detail")}</p></div>',
                unsafe_allow_html=True)
    if hidden:
        st.markdown(f'<div class="kb-meta">{t("graph_hidden_note", n=hidden, name=_esc(me.get("name")))}</div>',
                    unsafe_allow_html=True)


def _head(icon: str, color: str, title: str, meta: str) -> None:
    st.markdown(f'<div class="kb-row"><span class="kb-row-ic" style="--c:{color}"><span class="kb-ms">{icon}</span>'
                f'</span><div><b>{_esc(title)}</b><em>{meta}</em></div></div>', unsafe_allow_html=True)


def _toggle(bid: str, on: bool) -> None:
    """Bundle verbinden/trennen und sichtbar bestätigen."""
    before = set(session.load().get("selected", []))
    after = set((session.set_selected_ui(sorted(before | {bid})) if on else session.disconnect(bid))["selected"])
    for gone in sorted(before - after - {bid}):   # nur ein Kunde gleichzeitig
        st.toast(t("account_swapped", old=bundle_title(gone), new=bundle_title(bid)), icon=":material/swap_horiz:")
    st.toast(t("g_connected" if on else "g_disconnected", name=bundle_title(bid)),
             icon=":material/link:" if on else ":material/link_off:")


def _bundle_detail(platform, bid: str, col: dict) -> None:
    b = platform.bundles.get(bid)
    if not b:
        st.markdown(f'<div class="kb-empty">{t("graph_gone")}</div>', unsafe_allow_html=True)
        return
    connected = bid in session.load().get("selected", [])
    _head("folder_open", col.get(bid, "var(--muted)"), bundle_title(bid), _esc(f"{b.team or bid} · {b.size} {t('concepts')}"))
    if b.description:
        st.markdown(f'<div class="kb-desc-full">{_esc(b.description)}</div>', unsafe_allow_html=True)
    with st.container(horizontal=True, gap="small"):
        st.button(t("disconnect") if connected else t("connect"), key=f"g_conn_{bid}", type="secondary" if connected
                  else "primary", icon=":material/link_off:" if connected else ":material/link:",
                  on_click=_toggle, args=(bid, not connected))
        st.button(t("close"), key="g_close", type="tertiary", on_click=_clear)
    st.markdown(f'<div class="kb-meta">{t("graph_connect_hint")}</div>', unsafe_allow_html=True)


def _read_once(uid: str, stamp: str) -> dict | None:
    """Ein Konzept einmal je Auswahl lesen (und protokollieren), nicht bei jedem Rerun erneut."""
    key = (session.load().get("persona"), uid, stamp)   # andere Persona = neu prüfen
    cached = st.session_state.get("g_read")
    if cached and cached[0] == key:
        return cached[1]
    c = tools.read(uid)
    st.session_state["g_read"] = (key, c)
    return c


def _body_view(body: str) -> str:
    """Interne Links als Text, Fußnoten als Quellenliste am Ende statt aneinanderklebender Ziffern („12345678910“)."""
    body = FN_REF_RE.sub("", MD_LINK_RE.sub(r"\1", body))
    lines = body.splitlines()
    notes = [FN_DEF_RE.sub("", ln).strip() for ln in lines if FN_DEF_RE.match(ln)]
    text = "\n".join(ln for ln in lines if not FN_DEF_RE.match(ln)).rstrip()
    if notes:
        text += f"\n\n#### {t('chat_sources')}\n\n" + "\n".join(f"- {n}" for n in notes)
    return text


def _concept_detail(uid: str, col: dict, ask, stamp: str) -> None:
    try:
        c = _read_once(uid, stamp)
    except Exception as exc:  # Demo darf nie mit Traceback enden
        st.error(t("call_failed"))
        st.caption(f"{type(exc).__name__}: {exc}")
        return
    if not c:
        st.markdown(f'<div class="kb-empty">{t("graph_gone")}</div>', unsafe_allow_html=True)
        st.button(t("close"), key="g_close", type="tertiary", on_click=_clear)
        return
    meta = c["meta"]
    lvl_key, lvl_cls = LEVEL.get(str(meta.get("sensitivity", "")).lower(), ("level_conf", "bad"))
    _head("description", col.get(c["bundle"], "var(--muted)"), c["title"],
          f'{_esc(bundle_title(c["bundle"]))} · {_esc(meta.get("type") or t("concept"))} · '
          f'<span class="kb-flag {lvl_cls}">{t(lvl_key)}</span>')

    editing = st.session_state.get("g_edit") and c["editable"]
    with st.container(horizontal=True, gap="small", key="kb-detail-actions"):
        if not editing:
            st.button(t("edit"), key="g_edit_btn", icon=":material/edit:", disabled=not c["editable"],
                      type="primary" if c["editable"] else "secondary",
                      help=None if c["editable"] else c["edit_reason"],
                      on_click=lambda: st.session_state.update(g_edit=True))
            if ask and c["bundle"] in session.load().get("selected", []):
                st.button(t("graph_ask"), key="g_ask", icon=":material/chat_bubble:", type="secondary",
                          on_click=ask, args=(t("graph_ask_q", title=c["title"], uid=c["uid"]),))
        st.button(t("close"), key="g_close", type="tertiary", on_click=_clear)
    if not c["editable"]:
        st.markdown(f'<div class="kb-meta">{_esc(c["edit_reason"])}</div>', unsafe_allow_html=True)

    if editing:
        _editor(c)
        return
    with st.container(height=460, key="kb-detail-body", border=False):
        if meta.get("description"):
            st.markdown(f'<div class="kb-desc-full">{_esc(meta["description"])}</div>', unsafe_allow_html=True)
        st.markdown(_body_view(c["body"]))
    for kind, label, items in (("out", t("links_out"), c["links"]), ("in", t("links_in"), c["backlinks"])):
        if items:
            st.markdown(f'<p class="kb-col-title">{label} · {len(items)}</p>', unsafe_allow_html=True)
            with st.container(horizontal=True, gap="small", key=f"kb-rel-{kind}"):
                for n, (target, title) in enumerate(items[:24]):
                    st.button(title, key=f"g_rel_{kind}_{n}", on_click=_select, args=(target,), help=target)
    st.markdown(f'<div class="kb-meta">{_esc(c["uid"])}</div>', unsafe_allow_html=True)


def _editor(c: dict) -> None:
    raw = tools.raw(c["uid"])
    if raw is None:
        st.markdown(f'<div class="kb-empty">{t("graph_gone")}</div>', unsafe_allow_html=True)
        return
    key = f"g_text_{c['uid']}"
    text = st.text_area(t("edit"), value=raw, key=key, height=440, label_visibility="collapsed")
    st.markdown(f'<div class="kb-meta">{t("edit_hint")}</div>', unsafe_allow_html=True)
    with st.container(horizontal=True, gap="small"):
        save = st.button(t("save"), key="g_save", type="primary", icon=":material/check:", disabled=text == raw)
        if st.button(t("cancel_edit"), key="g_cancel", type="tertiary"):
            st.session_state["g_edit"] = False
            st.session_state.pop(key, None)
            st.rerun()
    if save:
        try:
            err = tools.save(c["uid"], text)
        except Exception as exc:
            err = f"{type(exc).__name__}: {exc}"
        if err:
            st.error(err)
            return
        st.session_state["g_edit"] = False
        st.session_state.pop(key, None)
        _cached_graph.clear()
        st.toast(t("saved", title=c["title"]))
        st.rerun()
