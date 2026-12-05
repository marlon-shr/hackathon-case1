"""OpenCode-Läufe aus der Oberfläche starten (ohne CLI für den Nutzer).

Ein Lauf = `opencode run "<Auftrag>"` im Repo-Ordner, Ausgabe in ausgaben/<persona>/lauf.log.
Es gelten dieselben Rechte wie bei OpenCode im Terminal (opencode.json, MCP, Policy).
Modell: in der Oberfläche gewählt (solution/modelle.yaml, gemerkt in session.json), sonst LLM_MODEL
aus der Umgebung oder .env; sonst der Standard von OpenCode.
Jeder Lauf kostet Guthaben – deshalb startet nur ein Klick ihn, nie ein Rerun.
"""
from __future__ import annotations

import os
import re
import shlex
import shutil
import subprocess
import time
from pathlib import Path

from . import tokens

REPO_DIR = Path(__file__).resolve().parents[2]
ANSI_RE = re.compile(r"\x1b\[[0-9;?]*[A-Za-z]")

# Laufende Prozesse je Ausgabeordner – überlebt Reruns, weil das Modul im Speicher bleibt.
RUNS: dict[str, dict] = {}


def _opencode_cmd() -> list[str] | None:
    override = os.getenv("OPENCODE_CMD")   # z. B. für Tests ohne Guthaben: eigener Befehl statt OpenCode
    if override:
        return shlex.split(override, posix=False)
    found = shutil.which("opencode")
    if not found:   # Standard-Installationsort von OpenCode, falls nicht im PATH
        for cand in (Path.home() / ".opencode" / "bin" / "opencode", Path.home() / ".opencode" / "bin" / "opencode.exe"):
            if cand.exists():
                return [str(cand)]
        return None
    exe = Path(found).parent / "node_modules" / "opencode-ai" / "bin" / "opencode.exe"
    return [str(exe)] if exe.exists() else [found]


def _env_value(name: str) -> str | None:
    """Wert aus der Umgebung, sonst aus .env im Repo-Ordner."""
    if os.getenv(name):
        return os.getenv(name)
    env = REPO_DIR / ".env"
    if env.exists():
        for line in env.read_text(encoding="utf-8", errors="replace").splitlines():
            if line.strip().startswith(f"{name}="):
                return line.split("=", 1)[1].strip().strip('"').strip("'") or None
    return None


MODELS_FILE = REPO_DIR / "solution" / "modelle.yaml"
_MODELS_CACHE: dict = {"mtime": None, "items": [], "error": None}


def models() -> list[dict]:
    """Feste Auswahl aus solution/modelle.yaml: [{id, name, art}], id im OpenRouter-Format anbieter/modell.
    Neu gelesen, sobald sich die Datei ändert (neues Modell = Datenänderung, kein Neustart)."""
    try:
        mtime = MODELS_FILE.stat().st_mtime
    except OSError:
        _MODELS_CACHE.update(mtime=None, items=[], error="modelle.yaml fehlt")
        return []
    if mtime != _MODELS_CACHE["mtime"]:
        items, error = [], None
        try:
            import yaml
            raw = yaml.safe_load(MODELS_FILE.read_text(encoding="utf-8")) or {}
            for e in raw.get("modelle") or []:
                mid = str((e or {}).get("id") or "").strip().removeprefix("openrouter/")
                if re.fullmatch(r"[a-z0-9][a-z0-9._-]*/[A-Za-z0-9][A-Za-z0-9._:-]*", mid) and mid not in {i["id"] for i in items}:
                    items.append({"id": mid, "name": str(e.get("name") or mid), "art": str(e.get("art") or "")})
        except Exception as exc:   # kaputte Datei: Oberfläche zeigt den Fehler, „Standard“ geht weiter
            items, error = [], f"{type(exc).__name__}: {exc}"
        _MODELS_CACHE.update(mtime=mtime, items=items, error=error)
    return list(_MODELS_CACHE["items"])


def models_error() -> str | None:
    models()
    return _MODELS_CACHE["error"]


def chosen() -> str | None:
    """In der Oberfläche gewähltes Modell ("model" in .state/session.json), roh – None = Standard aus .env.
    Bewusst session.json statt st.session_state: gilt so für Chat, Agent-Start und Tokenvorhersage
    gleichermaßen, überlebt Neuladen und braucht kein Streamlit (wie Persona und Bundle-Auswahl)."""
    try:
        from kb import session
        value = session.load().get("model")
    except Exception:
        return None
    return str(value).strip() if value else None


def set_chosen(model_id: str | None) -> bool:
    """Modell für Chat und Agent wählen. Nur ids aus modelle.yaml; None/"" = Standard aus .env."""
    from kb import session
    data = session.load()
    if not model_id:
        data.pop("model", None)
    elif model_id in {m["id"] for m in models()}:
        data["model"] = model_id
    else:
        return False
    session.save(data)
    return True


def key_available() -> bool:
    """OpenRouter-Key da? Aus Umgebung/.env oder aus OpenCodes eigener Anmeldung (opencode auth login)."""
    if _env_value("OPENROUTER_API_KEY"):
        return True
    auth = Path(os.getenv("XDG_DATA_HOME") or Path.home() / ".local" / "share") / "opencode" / "auth.json"
    try:
        import json
        return "openrouter" in json.loads(auth.read_text(encoding="utf-8"))
    except (OSError, ValueError, TypeError):
        return False


def model(explicit: str | None = None) -> str | None:
    """Modell für `opencode run -m`. Reihenfolge: ausdrücklich übergeben (Skripte) → in der Oberfläche
    gewählt (nur aus modelle.yaml) → LLM_MODEL aus .env. LLM_MODEL steht laut Projektregel im
    OpenRouter-Format (anbieter/modell). OpenCode braucht dafür den Anbieter davor: openrouter/anbieter/modell."""
    if not explicit:
        pick = chosen()
        if pick and pick in {m["id"] for m in models()}:
            return f"openrouter/{pick}"
    m = explicit or _env_value("LLM_MODEL")
    if m and not m.startswith(("openrouter/", "opencode/")) and key_available():
        m = f"openrouter/{m}"
    return m


def model_problem() -> tuple[str, dict] | None:
    """Warum mit dem gewählten Modell gerade kein Lauf geht – (i18n-Schlüssel, Werte) oder None."""
    pick = chosen()
    if pick and pick not in {m["id"] for m in models()}:
        return "model_unknown", {"model": pick}
    m = model() or ""
    if m.startswith("openrouter/") and not key_available():
        return "model_no_key", {}
    return None


def model_problem_text(lang: str = "DE") -> str | None:
    """model_problem() als Satz (Texte aus ui/i18n.py), für Aufrufer ohne eigene Übersetzung."""
    prob = model_problem()
    if not prob:
        return None
    try:
        from .i18n import T
        de, en = T[prob[0]]
        return (en if lang == "EN" else de).format(**prob[1])
    except Exception:
        return f"Modell nicht nutzbar: {prob[0]}"


def run_env() -> dict:
    """Umgebung für OpenCode: OPENROUTER_API_KEY aus .env mitgeben (OpenCode liest .env nicht selbst)."""
    env = dict(os.environ)
    # Unsere CLAUDE.md und .claude/skills sind Entwicklungsregeln, keine Anweisungen für den 3C-Agenten
    env["OPENCODE_DISABLE_CLAUDE_CODE"] = "1"
    key = _env_value("OPENROUTER_API_KEY")
    if key:
        env["OPENROUTER_API_KEY"] = key
    return env


_model = model   # alter Name


def available() -> bool:
    return _opencode_cmd() is not None


def model_label() -> str:
    """Anzeigename des Modells, das Chat und Agent gerade nutzen (Name aus modelle.yaml, sonst die ID)."""
    m = _model()
    if not m:
        return "Standardmodell von OpenCode"
    short = m.removeprefix("openrouter/")
    return next((x["name"] for x in models() if x["id"] == short), short)


def start(key: str, prompt: str, out_dir: Path, meta: dict | None = None, lang: str = "DE") -> str | None:
    """Startet einen Lauf. Rückgabe: Fehlermeldung oder None.
    meta (persona, bundles, knowledge): damit wird der Lauf danach für die Tokenvorhersage nachgemessen."""
    if is_running(key):
        return "Es läuft bereits ein Agent für diese Persona."
    cmd = _opencode_cmd()
    if not cmd:
        return "OpenCode ist auf diesem Rechner nicht installiert (Befehl `opencode` fehlt)."
    if problem := model_problem_text(lang):
        return problem
    model = _model()
    args = cmd + ["run"] + (["-m", model] if model else []) + [prompt]
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        log_path = out_dir / "lauf.log"
        log = log_path.open("w", encoding="utf-8")
        log.write(f"Start {time.strftime('%H:%M:%S')} · Modell: {model or 'Standard'}\nAuftrag: {prompt}\n\n")
        log.flush()
        flags = subprocess.CREATE_NO_WINDOW if os.name == "nt" else 0
        proc = subprocess.Popen(args, cwd=REPO_DIR, stdout=log, stderr=subprocess.STDOUT, env=run_env(),
                                stdin=subprocess.DEVNULL, creationflags=flags)
    except Exception as exc:
        return f"Der Agent konnte nicht gestartet werden: {exc}"
    RUNS[key] = {"proc": proc, "log": log, "log_path": log_path, "started": time.time(), "meta": meta}
    return None


def is_running(key: str) -> bool:
    run = RUNS.get(key)
    return bool(run and run["proc"].poll() is None)


def status(key: str) -> dict | None:
    """{running, seconds, returncode, tail} oder None, wenn es keinen Lauf gab."""
    run = RUNS.get(key)
    if not run:
        return None
    code = run["proc"].poll()
    if code is not None and not run["log"].closed:
        run["log"].close()
        if code == 0 and run.get("meta"):   # Tokens nachmessen (nur erfolgreiche Läufe sind repräsentativ)
            try:
                run["tokens"] = tokens.record("angebot", run["meta"], run["started"], time.time())
            except Exception:
                run["tokens"] = None
    try:
        text = run["log_path"].read_text(encoding="utf-8", errors="replace")
    except OSError:
        text = ""
    lines = [ln for ln in ANSI_RE.sub("", text).splitlines() if ln.strip()]
    return {"running": code is None, "seconds": int(time.time() - run["started"]),
            "returncode": code, "tail": "\n".join(lines[-12:]), "tokens": run.get("tokens")}


def stop(key: str) -> None:
    run = RUNS.get(key)
    if run and run["proc"].poll() is None:
        run["proc"].terminate()
