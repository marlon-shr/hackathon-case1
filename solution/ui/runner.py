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

# Anbieter, die OpenCode direkt kennt, und die Umgebungsvariable für ihren API-Key (laut OpenCode/models.dev).
# Neuer Anbieter = eine Zeile hier. OpenRouter bleibt der Standard (ein Key für viele Modelle).
PROVIDERS: dict[str, tuple[str, str]] = {
    "openrouter": ("OpenRouter", "OPENROUTER_API_KEY"),
    "openai": ("OpenAI", "OPENAI_API_KEY"),
    "anthropic": ("Anthropic", "ANTHROPIC_API_KEY"),
    "google": ("Google Gemini", "GOOGLE_GENERATIVE_AI_API_KEY"),
    "mistral": ("Mistral", "MISTRAL_API_KEY"),
    "deepseek": ("DeepSeek", "DEEPSEEK_API_KEY"),
    "xai": ("xAI", "XAI_API_KEY"),
    "groq": ("Groq", "GROQ_API_KEY"),
}
_ID_RE = re.compile(r"[A-Za-z0-9][A-Za-z0-9._:-]*(/[A-Za-z0-9][A-Za-z0-9._:-]*)*")
_KEY_RE = re.compile(r"[A-Za-z0-9_\-.:]{16,400}")


def models() -> list[dict]:
    """Auswahl aus solution/modelle.yaml: [{key, anbieter, id, name, art}].
    key = Modell für OpenCode (anbieter/id), z. B. openrouter/google/gemini-3.8-flash oder openai/gpt-5.2.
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
                e = e or {}
                prov = str(e.get("anbieter") or "openrouter").strip().lower()
                mid = str(e.get("id") or "").strip().removeprefix(f"{prov}/")
                key = f"{prov}/{mid}"
                if prov in PROVIDERS and _ID_RE.fullmatch(mid) and key not in {i["key"] for i in items}:
                    items.append({"key": key, "anbieter": prov, "id": mid, "name": str(e.get("name") or mid),
                                  "art": str(e.get("art") or "")})
        except Exception as exc:   # kaputte Datei: Oberfläche zeigt den Fehler, „Standard“ geht weiter
            items, error = [], f"{type(exc).__name__}: {exc}"
        _MODELS_CACHE.update(mtime=mtime, items=items, error=error)
    return list(_MODELS_CACHE["items"])


def models_error() -> str | None:
    models()
    return _MODELS_CACHE["error"]


def _resolve(value: str | None) -> str | None:
    """Gespeicherten Wert auf einen Eintrag der Liste abbilden (alte Werte ohne „openrouter/“ gehen weiter)."""
    keys = {m["key"] for m in models()}
    if not value:
        return None
    return value if value in keys else f"openrouter/{value}" if f"openrouter/{value}" in keys else None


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


def chosen_key() -> str | None:
    """Gewähltes Modell als Listen-Schlüssel, None = Standard oder unbekannt."""
    return _resolve(chosen())


def set_chosen(model_key: str | None) -> bool:
    """Modell für Chat und Agent wählen. Nur Einträge aus modelle.yaml; None/"" = Standard aus .env."""
    from kb import session
    data = session.load()
    if not model_key:
        data.pop("model", None)
    elif key := _resolve(model_key):
        data["model"] = key
    else:
        return False
    session.save(data)
    return True


def _auth_providers() -> set[str]:
    """Anbieter, bei denen OpenCode selbst angemeldet ist (opencode auth login). Nur die Namen, nie die Keys."""
    auth = Path(os.getenv("XDG_DATA_HOME") or Path.home() / ".local" / "share") / "opencode" / "auth.json"
    try:
        import json
        return set(json.loads(auth.read_text(encoding="utf-8")))
    except (OSError, ValueError, TypeError):
        return set()


def provider_key_available(provider: str) -> bool:
    """API-Key für den Anbieter da? Aus Umgebung/.env oder aus OpenCodes eigener Anmeldung."""
    env_name = PROVIDERS.get(provider, ("", ""))[1]
    return bool(env_name and _env_value(env_name)) or provider in _auth_providers()


def key_available() -> bool:
    """OpenRouter-Key da?"""
    return provider_key_available("openrouter")


def save_key(provider: str, api_key: str) -> str | None:
    """API-Key des Anbieters in .env im Repo-Ordner ablegen (steht in .gitignore, wird nie committet).
    Rückgabe: Fehler (i18n-Schlüssel) oder None. Der Key wird nirgends angezeigt oder geloggt."""
    if provider not in PROVIDERS:
        return "conn_bad_provider"
    api_key = (api_key or "").strip()
    if not _KEY_RE.fullmatch(api_key):
        return "conn_bad_key"
    name = PROVIDERS[provider][1]
    env = REPO_DIR / ".env"
    lines = env.read_text(encoding="utf-8", errors="replace").splitlines() if env.exists() else []
    lines = [ln for ln in lines if not ln.strip().startswith(f"{name}=")] + [f"{name}={api_key}"]
    tmp = env.with_suffix(".tmp")
    tmp.write_text("\n".join(lines) + "\n", encoding="utf-8")
    tmp.replace(env)
    os.environ[name] = api_key   # gilt sofort, ohne Neustart
    _PROVIDER_MODELS.pop(provider, None)
    return None


_PROVIDER_MODELS: dict[str, list[str]] = {}


def provider_models(provider: str) -> tuple[list[str], str | None]:
    """Modelle, die OpenCode für den Anbieter kennt (`opencode models <anbieter>`, kostet kein Guthaben).
    Rückgabe: (IDs ohne Anbieter-Präfix, Fehlertext oder None). Erfolgreiche Listen werden gemerkt."""
    if provider not in PROVIDERS:
        return [], "conn_bad_provider"
    if provider in _PROVIDER_MODELS:
        return _PROVIDER_MODELS[provider], None
    cmd = _opencode_cmd()
    if not cmd:
        return [], "ask_no_opencode"
    try:
        flags = subprocess.CREATE_NO_WINDOW if os.name == "nt" else 0
        res = subprocess.run(cmd + ["models", provider], cwd=REPO_DIR, env=run_env(), capture_output=True,
                             text=True, encoding="utf-8", errors="replace", timeout=90,
                             stdin=subprocess.DEVNULL, creationflags=flags)
    except Exception:
        return [], "conn_list_failed"
    ids = sorted({ln.strip().removeprefix(f"{provider}/") for ln in ANSI_RE.sub("", res.stdout).splitlines()
                  if ln.strip().startswith(f"{provider}/")})
    if not ids:
        return [], "conn_no_models"
    _PROVIDER_MODELS[provider] = ids
    return ids, None


def add_model(provider: str, model_id: str, name: str = "", art: str = "") -> str | None:
    """Modell an die Liste in modelle.yaml anhängen – nur wenn OpenCode es beim Anbieter kennt.
    Rückgabe: Fehler (i18n-Schlüssel) oder None. Kommentare in der Datei bleiben erhalten."""
    model_id = (model_id or "").strip().removeprefix(f"{provider}/")
    ids, err = provider_models(provider)
    if err:
        return err
    if model_id not in ids:
        return "conn_unknown_model"
    key = f"{provider}/{model_id}"
    if key in {m["key"] for m in models()}:
        return None
    name = re.sub(r"[^\w .,()+/-]", "", name or "").strip()[:60] or model_id
    art = art if art in ("schnell", "gruendlich") else ""
    entry = (f"  - anbieter: {provider}\n    id: \"{model_id}\"\n    name: \"{name}\"\n"
             + (f"    art: {art}\n" if art else ""))
    text = MODELS_FILE.read_text(encoding="utf-8") if MODELS_FILE.exists() else "modelle:\n"
    MODELS_FILE.write_text(text.rstrip("\n") + "\n" + entry, encoding="utf-8")
    _MODELS_CACHE["mtime"] = None
    return None if key in {m["key"] for m in models()} else "conn_save_failed"


def model(explicit: str | None = None) -> str | None:
    """Modell für `opencode run -m`. Reihenfolge: ausdrücklich übergeben (Skripte) → in der Oberfläche
    gewählt (nur aus modelle.yaml) → LLM_MODEL aus .env. LLM_MODEL steht laut Projektregel im
    OpenRouter-Format (anbieter/modell). OpenCode braucht dafür den Anbieter davor: openrouter/anbieter/modell."""
    if not explicit:
        if key := chosen_key():
            return key
    m = explicit or _env_value("LLM_MODEL")
    if m and not m.startswith(("openrouter/", "opencode/")) and key_available():
        m = f"openrouter/{m}"
    return m


def model_problem() -> tuple[str, dict] | None:
    """Warum mit dem gewählten Modell gerade kein Lauf geht – (i18n-Schlüssel, Werte) oder None."""
    pick = chosen()
    if pick and not _resolve(pick):
        return "model_unknown", {"model": pick}
    prov = (model() or "").split("/", 1)[0]
    if prov in PROVIDERS and not provider_key_available(prov):
        return ("model_no_key", {}) if prov == "openrouter" else ("model_no_key_for", {"provider": PROVIDERS[prov][0]})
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
    """Umgebung für OpenCode: API-Keys aus .env mitgeben (OpenCode liest .env nicht selbst)."""
    env = dict(os.environ)
    # Unsere CLAUDE.md und .claude/skills sind Entwicklungsregeln, keine Anweisungen für den 3C-Agenten
    env["OPENCODE_DISABLE_CLAUDE_CODE"] = "1"
    for _, env_name in PROVIDERS.values():
        key = _env_value(env_name)
        if key:
            env[env_name] = key
    return env


_model = model   # alter Name


def available() -> bool:
    return _opencode_cmd() is not None


def model_label() -> str:
    """Anzeigename des Modells, das Chat und Agent gerade nutzen (Name aus modelle.yaml, sonst die ID)."""
    m = _model()
    if not m:
        return "Standardmodell von OpenCode"
    return next((x["name"] for x in models() if x["key"] == m), m.removeprefix("openrouter/"))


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
        run["ended"] = time.time()   # Dauer einfrieren: "Fertig nach …" zählt sonst bei jedem Neuladen weiter
        if code == 0 and run.get("meta"):   # Tokens nachmessen (nur erfolgreiche Läufe sind repräsentativ)
            try:
                run["tokens"] = tokens.record("angebot", run["meta"], run["started"], run["ended"])
            except Exception:
                run["tokens"] = None
    try:
        text = run["log_path"].read_text(encoding="utf-8", errors="replace")
    except OSError:
        text = ""
    lines = [ln for ln in ANSI_RE.sub("", text).splitlines() if ln.strip()]
    return {"running": code is None, "seconds": int(run.get("ended", time.time()) - run["started"]),
            "returncode": code, "tail": "\n".join(lines[-12:]), "tokens": run.get("tokens")}


def stop(key: str) -> None:
    run = RUNS.get(key)
    if run and run["proc"].poll() is None:
        run["proc"].terminate()
