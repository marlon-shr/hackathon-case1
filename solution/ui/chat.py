"""Chat mit dem Agenten in der Oberfläche (T3): Frage stellen, belegte Antwort lesen.

Eine Frage = ein `opencode run --format json`. Rückfragen setzen dieselbe OpenCode-Sitzung fort
(`-s <id>`), der Agent kennt also das Gespräch. Es gelten dieselben Rechte wie überall:
Skill, MCP-Werkzeuge, Persona und Bundle-Auswahl aus .state/session.json.

Verlauf je Persona-Sitzung in ausgaben/<persona>/chat/<sitzung>.json (der Agent darf dort
schreiben, liest den Verlauf aber nie: Er bekommt das Gespräch nur über seine eigene Sitzung).
"""
from __future__ import annotations

import json
import os
import re
import subprocess
import time
from datetime import datetime
from pathlib import Path

from . import runner, tokens

PROMPT = ("Nutze den Skill bundles-kombinieren. Beantworte die Frage direkt hier im Chat, so kurz wie "
          "möglich und so ausführlich wie nötig. Belege jede Aussage mit der Konzept-ID in Backticks "
          "(`bundle:pfad`). Schreibe keine Dateien (kein save_result). Bezieht sich die Frage auf eine "
          "Ausschreibung oder RfP, lies sie zuerst mit read_input.\n\nFrage: {q}")
TIMEOUT_S = 600
UID_RE = re.compile(r"`([a-z0-9-]+/[a-z0-9-]+):([A-Za-z0-9_./-]+[A-Za-z0-9_-])`")
TOOL_LABEL = {"search": "sucht", "open_concept": "öffnet", "follow_links": "folgt Links von",
              "list_bundles": "liest den Katalog", "list_concepts": "listet", "suggest_bundles": "sucht Bundles zu",
              "connect_bundle": "verbindet", "disconnect_bundle": "trennt", "skill": "lädt Skill",
              "read_input": "liest die Ausschreibung", "save_result": "speichert"}

# Laufende Prozesse je Ereignisdatei – überlebt Reruns, weil das Modul im Speicher bleibt.
PROCS: dict[str, dict] = {}


# ---------------------------------------------------------------- Verlauf

def _dir(out_dir: Path) -> Path:
    return out_dir / "chat"


def _file(out_dir: Path, sid: str) -> Path:
    return _dir(out_dir) / f"{re.sub(r'[^A-Za-z0-9_-]+', '-', sid)}.json"


def load(out_dir: Path, sid: str) -> list[dict]:
    try:
        data = json.loads(_file(out_dir, sid).read_text(encoding="utf-8"))
        return data if isinstance(data, list) else []
    except (OSError, json.JSONDecodeError):
        return []


def _save(out_dir: Path, sid: str, turns: list[dict]) -> None:
    f = _file(out_dir, sid)
    f.parent.mkdir(parents=True, exist_ok=True)
    tmp = f.with_suffix(".tmp")
    tmp.write_text(json.dumps(turns, ensure_ascii=False, indent=1), encoding="utf-8")
    tmp.replace(f)


def reset(out_dir: Path, sid: str) -> None:
    """Neues Gespräch: alter Verlauf bleibt als Datei liegen (Nachweis), wird aber nicht mehr gezeigt."""
    f = _file(out_dir, sid)
    if f.exists():
        f.rename(f.with_name(f"{f.stem}-{datetime.now():%H%M%S}.alt.json"))


# ---------------------------------------------------------------- Frühere Chats (je Persona)
# Ein Chat = eine Datei chat/<chat-id>.json im Ordner der AKTIVEN Persona. Welcher Chat offen ist,
# steht als "chat" in .state/session.json; ein Persona-Wechsel startet eine neue Sitzung und damit
# einen neuen Chat. „Neuer Chat“ lässt den alten Verlauf liegen (archiviert) und beginnt eine neue Datei.

CHAT_ID_RE = re.compile(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,79}")
_EVENT_RE = re.compile(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,99}\.jsonl")


def valid_id(cid: str | None) -> bool:
    """Nur einfache Dateinamen ohne Pfadteile (kein /, \\, ..)."""
    cid = str(cid or "")
    return bool(CHAT_ID_RE.fullmatch(cid)) and ".." not in cid and Path(cid).name == cid


def new_id(sid: str) -> str:
    base = re.sub(r"[^A-Za-z0-9_-]+", "-", sid or "chat").strip("-") or "chat"
    return f"{base}-{datetime.now():%H%M%S}"


def active_id(out_dir: Path, sess: dict) -> str:
    """Offener Chat der Sitzung: "chat" aus session.json, wenn gültig, sonst die Session-ID (wie bisher)."""
    cid, sid = sess.get("chat"), str(sess.get("session_id") or "")
    if valid_id(cid) and ((sid and str(cid).startswith(sid)) or _file(out_dir, cid).is_file()):
        return str(cid)
    return re.sub(r"[^A-Za-z0-9_-]+", "-", str(sess.get("session_id") or "-"))


def history(out_dir: Path) -> list[dict]:
    """Alle Chats der Persona mit mindestens einer Frage, neueste zuerst:
    {id, title, ts, questions, running}."""
    items = []
    try:
        files = list(_dir(out_dir).glob("*.json"))
    except OSError:
        return []
    for f in files:
        cid = f.name.removesuffix(".json")
        if not valid_id(cid):
            continue
        turns = load(out_dir, cid)
        if not turns:
            continue
        first = turns[0]
        try:
            ts = datetime.fromisoformat(str(first.get("ts")))
        except ValueError:
            ts = datetime.fromtimestamp(f.stat().st_mtime)
        title = " ".join(str(first.get("q") or "").split())
        items.append({"id": cid, "title": title if len(title) <= 60 else title[:59] + "…", "ts": ts,
                      "questions": len(turns), "running": any(t.get("status") == "running" for t in turns)})
    return sorted(items, key=lambda x: x["ts"], reverse=True)


def delete(out_dir: Path, cid: str) -> bool:
    """Chat der Persona löschen (Verlauf + eigene Ereignisdateien). Laufende Chats nie."""
    if not valid_id(cid):
        return False
    f = _file(out_dir, cid)
    if not f.is_file() or f.parent != _dir(out_dir):
        return False
    turns = load(out_dir, cid)
    if any(t.get("status") == "running" for t in turns):
        return False
    # Ereignisdateien, die ein anderer Chat noch nennt (alte Archive teilten sich Namen), bleiben liegen
    others = {t.get("events") for x in _dir(out_dir).glob("*.json") if x != f
              for t in load(out_dir, x.name.removesuffix(".json"))}
    for t in turns:
        ev = str(t.get("events") or "")
        if _EVENT_RE.fullmatch(ev) and ev not in others:
            for p in (_dir(out_dir) / ev, (_dir(out_dir) / ev).with_suffix(".err")):
                p.unlink(missing_ok=True)
    f.unlink(missing_ok=True)
    return True


# ---------------------------------------------------------------- Ereignisse von OpenCode lesen

def _short(value, n: int = 60) -> str:
    s = " ".join(str(value).split())
    return s if len(s) <= n else s[: n - 1] + "…"


def parse(events_path: Path) -> dict:
    """{oc_session, text, steps:[(werkzeug, eingabe, status)], error}"""
    out = {"oc_session": None, "text": "", "steps": [], "error": ""}
    texts: dict[str, str] = {}
    try:
        lines = events_path.read_text(encoding="utf-8", errors="replace").splitlines()
    except OSError:
        return out
    for line in lines:
        try:
            ev = json.loads(line)
        except json.JSONDecodeError:
            continue
        if not isinstance(ev, dict):
            continue
        out["oc_session"] = ev.get("sessionID") or out["oc_session"]
        part = ev.get("part") or {}
        if ev.get("type") == "text" and part.get("text"):
            texts[part.get("id", str(len(texts)))] = part["text"]
        elif ev.get("type") == "tool_use":
            tool = str(part.get("tool", "")).removeprefix("bundles_")
            state = part.get("state") or {}
            inp = state.get("input") or {}
            arg = inp.get("query") or inp.get("concept_id") or inp.get("topic") or inp.get("bundle") or inp.get("name") or ""
            out["steps"].append((tool, _short(arg), state.get("status", "")))
        elif ev.get("type") == "error":
            err = ev.get("error") or part
            out["error"] = _short(err.get("data", {}).get("message") if isinstance(err, dict) and isinstance(err.get("data"), dict)
                                  else err, 300)
    out["text"] = "\n\n".join(texts.values()).strip()
    return out


def step_label(tool: str, arg: str) -> str:
    verb = TOOL_LABEL.get(tool, tool)
    return f"{verb} „{arg}“" if arg else verb


def cited(text: str) -> list[str]:
    """Konzept-IDs aus der Antwort, Reihenfolge wie im Text, ohne Doppelte."""
    seen: list[str] = []
    for b, c in UID_RE.findall(text):
        uid = f"{b}:{c.removesuffix('.md')}"
        if uid not in seen:
            seen.append(uid)
    return seen


# ---------------------------------------------------------------- Fragen und Status

def any_running() -> bool:
    """Läuft irgendeine Chat-Antwort? Dann darf die Persona nicht wechseln: Die Werkzeuge lesen
    die Persona bei jedem Aufruf neu, eine halbfertige Antwort liefe sonst mit fremden Rechten weiter."""
    return any(r["proc"].poll() is None for r in list(PROCS.values()))


def ask(out_dir: Path, sid: str, question: str, meta: dict | None = None, lang: str = "DE") -> str | None:
    """Startet die Antwort im Hintergrund. Rückgabe: Fehlermeldung oder None.
    meta (persona, bundles, knowledge): Lauf wird danach für die Tokenvorhersage nachgemessen."""
    question = question.strip()
    if not question:
        return "Bitte eine Frage eingeben."
    turns = load(out_dir, sid)
    if any(t.get("status") == "running" for t in turns):
        return "Der Agent beantwortet noch die letzte Frage."
    cmd = runner._opencode_cmd()
    if not cmd:
        return "OpenCode ist auf diesem Rechner nicht installiert (Befehl `opencode` fehlt)."
    if problem := runner.model_problem_text(lang):
        return problem
    prev = next((t.get("oc_session") for t in reversed(turns) if t.get("oc_session")), None)
    model = runner.model()
    args = cmd + ["run", "--format", "json"] + (["-m", model] if model else []) + (["-s", prev] if prev else [])
    args.append(PROMPT.format(q=question))
    n = len(turns) + 1
    events = _dir(out_dir) / f"{_file(out_dir, sid).stem}-{n:02d}.jsonl"
    try:
        events.parent.mkdir(parents=True, exist_ok=True)
        out_f = events.open("w", encoding="utf-8")
        err_f = events.with_suffix(".err").open("w", encoding="utf-8")
        flags = subprocess.CREATE_NO_WINDOW if os.name == "nt" else 0
        proc = subprocess.Popen(args, cwd=runner.REPO_DIR, stdout=out_f, stderr=err_f, env=runner.run_env(),
                                stdin=subprocess.DEVNULL, creationflags=flags)
    except Exception as exc:
        return f"Der Agent konnte nicht gestartet werden: {exc}"
    PROCS[str(events)] = {"proc": proc, "files": (out_f, err_f), "started": time.time(), "meta": meta}
    turns.append({"q": question, "ts": datetime.now().isoformat(timespec="seconds"), "status": "running",
                  "events": events.name, "model": model or "Standard", "answer": "", "steps": [],
                  "oc_session": prev, "seconds": 0})
    _save(out_dir, sid, turns)
    return None


def refresh(out_dir: Path, sid: str) -> tuple[list[dict], bool]:
    """Liest den Stand laufender Fragen nach. Rückgabe: (Verlauf, ist gerade eine fertig geworden?)."""
    turns = load(out_dir, sid)
    changed = finished = False
    for t in turns:
        if t.get("status") != "running":
            continue
        events = _dir(out_dir) / t["events"]
        run = PROCS.get(str(events))
        code = run["proc"].poll() if run else -9   # -9: App wurde neu gestartet, Prozess unbekannt
        if run and code is None and time.time() - run["started"] > TIMEOUT_S:
            run["proc"].terminate()
            code = -2
        info = parse(events)
        t.update(answer=info["text"], steps=info["steps"], oc_session=info["oc_session"] or t.get("oc_session"))
        if run:
            t["seconds"] = int(time.time() - run["started"])
        if code is None:
            continue
        if run:
            for f in run["files"]:
                f.close()
            PROCS.pop(str(events), None)
        err = info["error"]
        if not err and code != 0:
            try:
                tail = [ln for ln in runner.ANSI_RE.sub("", events.with_suffix(".err").read_text(
                    encoding="utf-8", errors="replace")).splitlines() if ln.strip()]
            except OSError:
                tail = []
            err = {-2: f"Abgebrochen nach {TIMEOUT_S // 60} Minuten.",
                   -9: "Unterbrochen (Oberfläche wurde neu gestartet)."}.get(code, "Abgebrochen." if code < 0 else "") or _short(" ".join(tail[-3:]), 300) \
                or f"OpenCode endete mit Code {code}."
        t["status"] = "done" if code == 0 and info["text"] else "failed"
        if run and run.get("meta") and t["status"] == "done":   # Tokens nachmessen für die Vorhersage
            try:
                m = tokens.record("frage", run["meta"], run["started"], time.time())
                t["tokens"] = m and {k: m[k] for k in ("total", "cost")}
            except Exception:
                pass
        t["error"] = "" if t["status"] == "done" else (err or "Keine Antwort erhalten.")
        changed = finished = True
    if changed or any(t.get("status") == "running" for t in turns):
        _save(out_dir, sid, turns)
    return turns, finished


def stop(out_dir: Path, sid: str) -> None:
    for t in load(out_dir, sid):
        run = PROCS.get(str(_dir(out_dir) / t.get("events", "")))
        if t.get("status") == "running" and run and run["proc"].poll() is None:
            run["proc"].terminate()


# ---------------------------------------------------------------- Darstellung (Streamlit)

EXAMPLES = ["Was sind unsere USPs für diesen Kunden, und welche Strategie empfiehlst du?",
            "Wem gehört die Leistung, die am besten passt, und wie reif ist sie?",
            "Welche Leistungen kombinieren wir für eine Migration mit festem Preis und 24/7-Betrieb?"]


def render(out_dir: Path, sid: str, selected: list[str], on_open) -> None:
    """Chat-Bereich. on_open(uid) öffnet ein Konzept in der gefilterten Leseansicht der App."""
    import streamlit as st

    def _ask(q: str) -> None:
        err = ask(out_dir, sid, q)
        if err:
            st.session_state[f"chat_err_{sid}"] = err

    turns = load(out_dir, sid)
    if not turns:
        st.markdown('<div class="kb-empty">Frag den Agenten etwas zu Kunden, Leistungen, Ownern oder Preismodellen. '
                    'Jede Antwort nennt ihre Quellen, und du kannst jede Quelle hier öffnen.</div>',
                    unsafe_allow_html=True)
        for n, ex in enumerate(EXAMPLES):
            st.button(ex, key=f"chat_ex_{sid}_{n}", type="tertiary", on_click=_ask, args=(ex,),
                      disabled=not selected)

    @st.fragment(run_every=2)
    def history() -> None:
        current, finished = refresh(out_dir, sid)
        for n, t in enumerate(current):
            with st.chat_message("user"):
                st.markdown(t["q"])
            with st.chat_message("assistant"):
                steps = t.get("steps") or []
                if t["status"] == "running":
                    secs = t.get("seconds", 0)
                    last = step_label(*steps[-1][:2]) if steps else "denkt nach"
                    st.markdown(f'<div class="kb-meta">Der Agent {last} … '
                                f'{secs // 60}:{secs % 60:02d} min · {len(steps)} Werkzeugaufrufe</div>',
                                unsafe_allow_html=True)
                    if t.get("answer"):
                        st.markdown(t["answer"])
                    st.button("Abbrechen", key=f"chat_stop_{sid}_{n}", type="tertiary",
                              on_click=stop, args=(out_dir, sid))
                    continue
                if t.get("answer"):
                    st.markdown(t["answer"])
                if t["status"] == "failed":
                    st.warning(t.get("error") or "Keine Antwort erhalten.")
                uids = cited(t.get("answer", ""))
                meta = (f"{len(steps)} Werkzeugaufruf{'' if len(steps) == 1 else 'e'} · "
                        f"{len(uids)} Quelle{'' if len(uids) == 1 else 'n'} · {t.get('seconds', 0)} s")
                with st.expander(meta):
                    if steps:
                        st.markdown("\n".join(f"{i}. {step_label(tool, arg)}"
                                              for i, (tool, arg, _) in enumerate(steps, 1)))
                    if uids:
                        st.markdown('<p class="kb-col-title">Quellen öffnen</p>', unsafe_allow_html=True)
                        for k, uid in enumerate(uids[:12]):
                            if st.button(uid, key=f"chat_src_{sid}_{n}_{k}", type="tertiary"):
                                on_open(uid)
        if finished:
            st.rerun(scope="app")   # Zugriffszahlen im Studio aktualisieren

    history()
    if err := st.session_state.pop(f"chat_err_{sid}", None):
        st.error(err)
    running = any(t.get("status") == "running" for t in turns)
    q = st.chat_input("Frage an den Agenten" if selected else "Erst links ein Bundle verbinden",
                      key=f"chat_in_{sid}", disabled=not selected or running)
    if q:
        _ask(q)
        st.rerun()
    if turns:
        st.button("Neues Gespräch", key=f"chat_reset_{sid}", type="tertiary", disabled=running,
                  on_click=reset, args=(out_dir, sid))
