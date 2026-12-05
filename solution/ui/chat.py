"""Chat mit dem echten OpenCode-Agenten (gleiche Rechte wie im Terminal: nur verbundene Bundles,
nur was die Persona sehen darf – das setzt der MCP-Server bei jedem Werkzeugaufruf durch).

Eine Frage = `opencode run --format json [--session <id>] "<Auftrag>"`. Die JSON-Ereignisse werden live
gelesen: Werkzeugaufrufe werden zu verständlichen Schritten, der Text zur Antwort. Folgefragen setzen
dieselbe OpenCode-Sitzung fort (echter Dialog). Der Verlauf liegt im Speicher des Servers je
Sitzungs-ID der Oberfläche – überlebt also auch ein Neuladen der Seite (z. B. Theme-Wechsel).
Jede Frage kostet Guthaben – deshalb startet nur ein Absenden eine Frage, nie ein Rerun.
"""
from __future__ import annotations

import json
import re
import time
from pathlib import Path

from . import runner

CHATS: dict[str, dict] = {}
LOG_NAME = "chat.log"
SOURCE_RE = re.compile(r"\b([a-z0-9-]+/[a-z0-9-]+):([A-Za-z0-9_./-]*[A-Za-z0-9_-])")

PROMPT = {
    "DE": ("Beantworte die Frage von {name} kurz und klar auf Deutsch. Nutze nur die Werkzeuge des "
           "MCP-Servers bundles und schreibe keine Dateien. Belege jede Aussage mit ihrer Quelle im Format "
           "`bundle:konzept-id`. Geben die verbundenen Bundles keine Antwort her, sag das ehrlich.\n\nFrage: {q}"),
    "EN": ("Answer {name}'s question briefly and clearly in English. Use only the tools of the MCP server "
           "bundles and do not write files. Back every statement with its source in the format "
           "`bundle:concept-id`. If the connected bundles do not contain an answer, say so honestly.\n\n"
           "Question: {q}"),
}


def _chat(sid: str) -> dict:
    return CHATS.setdefault(sid, {"messages": [], "oc_session": None, "pending": None})


def _key(sid: str) -> str:
    return f"chat:{sid}"


def history(sid: str) -> list[dict]:
    return _chat(sid)["messages"]


def is_busy(sid: str) -> bool:
    return _chat(sid)["pending"] is not None


def any_running() -> bool:
    """Läuft gerade irgendeine Chat-Antwort? Dann ist der Persona-Wechsel gesperrt (sonst fremde Rechte)."""
    return any(c["pending"] is not None for c in CHATS.values())


def reset(sid: str) -> None:
    runner.stop(_key(sid))
    CHATS.pop(sid, None)


def stop(sid: str) -> None:
    runner.stop(_key(sid))


def ask(sid: str, question: str, name: str, out_dir: Path, lang: str = "DE") -> str | None:
    """Frage starten. Rückgabe: Fehlermeldung oder None."""
    c = _chat(sid)
    if c["pending"]:
        return None
    extra = ["--format", "json"] + (["--session", c["oc_session"]] if c["oc_session"] else [])
    prompt = PROMPT.get(lang, PROMPT["DE"]).format(name=name or "?", q=question.strip())
    err = runner.start(_key(sid), prompt, out_dir, extra_args=extra, log_name=LOG_NAME)
    if err:
        return err
    c["messages"].append({"role": "user", "text": question.strip()})
    c["pending"] = {"question": question.strip(), "started": time.time()}
    return None


def _parse(text: str) -> dict:
    """JSON-Ereignisse von `opencode run --format json` → Schritte, Antworttext, Sitzung, Fehler.
    Robust: Zeilen, die kein JSON sind (Kopfzeile, Warnungen), werden übersprungen."""
    steps, parts, errors, session = [], [], [], None
    for line in text.splitlines():
        line = line.strip()
        if not line.startswith("{"):
            continue
        try:
            ev = json.loads(line)
        except json.JSONDecodeError:
            continue
        session = ev.get("sessionID") or session
        part = ev.get("part") or {}
        kind = ev.get("type")
        if kind == "text" and part.get("text"):
            parts.append(part["text"])
        elif kind == "tool_use":
            state = part.get("state") or {}
            tool = str(part.get("tool") or "")
            steps.append({"tool": tool.split("_", 1)[1] if tool.startswith("bundles_") else tool,
                          "input": state.get("input") or {}, "status": state.get("status") or "",
                          "denied": "kein zugriff" in str(state.get("output") or "").lower()})
        elif kind == "error":
            err = ev.get("error") or {}
            errors.append(str((err.get("data") or {}).get("message") or err.get("name") or err or "Fehler"))
    return {"steps": steps, "text": "\n\n".join(p.strip() for p in parts if p.strip()),
            "session": session, "errors": errors}


def sources(text: str) -> list[str]:
    """Zitierte Konzepte in der Antwort (Reihenfolge wie im Text, ohne Doppelte, ohne .md)."""
    seen: list[str] = []
    for b, p in SOURCE_RE.findall(text or ""):
        uid = f"{b}:{p.removesuffix('.md')}"
        if uid not in seen:
            seen.append(uid)
    return seen


def poll(sid: str) -> dict | None:
    """Live-Stand der laufenden Frage: {done, seconds, steps, text}. Ist sie fertig, landet die Antwort
    im Verlauf und es kommt einmal done=True zurück; ohne laufende Frage None."""
    c = _chat(sid)
    if not c["pending"]:
        return None
    run = runner.RUNS.get(_key(sid))
    stat = runner.status(_key(sid))
    try:
        raw = run["log_path"].read_text(encoding="utf-8", errors="replace") if run else ""
    except OSError:
        raw = ""
    parsed = _parse(raw)
    seconds = int(time.time() - c["pending"]["started"])
    if stat and stat["running"]:
        return {"done": False, "seconds": seconds, **parsed}
    if parsed["session"]:
        c["oc_session"] = parsed["session"]
    error = None
    if not parsed["text"]:
        error = "; ".join(parsed["errors"]) or (stat["tail"][-400:] if stat else "") or "keine Ausgabe"
    c["messages"].append({"role": "assistant", "text": parsed["text"], "steps": parsed["steps"],
                          "sources": sources(parsed["text"]), "seconds": seconds, "error": error,
                          "code": stat["returncode"] if stat else None})
    c["pending"] = None
    return {"done": True, "seconds": seconds, **parsed}
