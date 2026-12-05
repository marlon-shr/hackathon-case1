"""Gemeinsamer Zustand zwischen Oberfläche und Agent-Werkzeugen.

Die Oberfläche schreibt Persona + ausgewählte Bundles in .state/session.json,
der MCP-Server liest die Datei bei JEDEM Werkzeugaufruf neu.
=> Auswahl ändern wirkt sofort in der nächsten Antwort, ohne Neustart/Config.
Persona kommt nie vom Agenten (kein Parameter in den Werkzeugen).
"""
from __future__ import annotations

import json
import os
import re
import uuid
from datetime import datetime
from pathlib import Path

from .registry import SOLUTION_DIR

STATE_DIR = Path(os.environ.get("KB_STATE_DIR", SOLUTION_DIR / ".state"))
SESSION_FILE = STATE_DIR / "session.json"
INPUT_ROOT = SOLUTION_DIR / "eingaben"   # je Persona ein Unterordner; der Agent liest nur über read_input
OUTPUT_ROOT = SOLUTION_DIR / "ausgaben"  # je Persona ein Unterordner; der Agent schreibt nur über save_result
_ID_RE = re.compile(r"[a-z0-9][a-z0-9-]{0,63}")


def load() -> dict:
    try:
        data = json.loads(SESSION_FILE.read_text(encoding="utf-8"))
        if isinstance(data, dict):
            data.setdefault("selected", [])
            return data
    except (OSError, json.JSONDecodeError):
        pass
    return {"session_id": None, "persona": None, "selected": []}


def save(data: dict) -> dict:
    STATE_DIR.mkdir(parents=True, exist_ok=True)
    data["updated"] = datetime.now().isoformat(timespec="seconds")
    tmp = SESSION_FILE.with_suffix(".tmp")
    tmp.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")
    tmp.replace(SESSION_FILE)   # atomar, damit der Agent nie eine halbe Datei liest
    return data


def start(persona: str) -> dict:
    """Neue Sitzung: Persona-Wechsel = neue Session-ID + leere Auswahl."""
    return save({"session_id": uuid.uuid4().hex[:8], "persona": persona, "selected": []})


def _one_account(old: list[str], new: list[str]) -> list[str]:
    """Höchstens ein Kunden-Bundle (account/…): ein Angebot gilt einem Kunden, Kundendaten mischen sich nie.
    Bei mehreren gewinnt der zuletzt hinzugekommene Kunde."""
    accounts = [b for b in new if b.startswith("account/")]
    if len(accounts) <= 1:
        return new
    added = [b for b in accounts if b not in old]
    keep = added[-1] if added else accounts[-1]
    return [b for b in new if not b.startswith("account/") or b == keep]


def set_selected(bundle_ids: list[str]) -> dict:
    data = load()
    data["selected"] = sorted(set(bundle_ids))
    return save(data)


def set_selected_ui(bundle_ids: list[str]) -> dict:
    """Wie set_selected, aber mit der Regel der Oberfläche: höchstens ein Kunde.
    Skripte und Nachweise (z. B. T4-Proben über zwei Accounts) nutzen bewusst set_selected."""
    return set_selected(_one_account(load().get("selected", []), list(bundle_ids)))


def connect(bundle_id: str) -> dict:
    data = load()
    return set_selected(data["selected"] + [bundle_id])


def disconnect(bundle_id: str) -> dict:
    data = load()
    return set_selected([b for b in data["selected"] if b != bundle_id])


# ---------------------------------------------------------------- Ordner je Persona

def persona_dir(root: Path, persona: str | None) -> Path | None:
    """Ordner der Persona unter root. None, wenn die ID kein sicherer Ordnername ist (keine Pfadteile)."""
    if not persona or not _ID_RE.fullmatch(str(persona)):
        return None
    return root / str(persona)


# ---------------------------------------------------------------- Eingabe (Ausschreibung, Situation)

def set_input(name: str, text: str) -> str:
    """Eingabe der aktiven Persona speichern und als aktuelle Eingabe merken. Rückgabe: Dateiname."""
    data = load()
    folder = persona_dir(INPUT_ROOT, data.get("persona"))
    if folder is None:
        raise ValueError("Keine Persona aktiv.")
    stem = re.sub(r"[^A-Za-z0-9._-]+", "-", Path(str(name or "eingabe")).stem).strip("-.")[:40] or "eingabe"
    fname = f"{datetime.now():%H%M%S}-{stem}.md"
    folder.mkdir(parents=True, exist_ok=True)
    (folder / fname).write_text(text, encoding="utf-8")
    data["input"] = fname
    save(data)
    return fname


def clear_input() -> dict:
    data = load()
    data.pop("input", None)
    return save(data)


def input_file(data: dict | None = None) -> Path | None:
    """Aktuelle Eingabe der Persona – nur aus ihrem eigenen Ordner, sonst None."""
    data = data if data is not None else load()
    folder = persona_dir(INPUT_ROOT, data.get("persona"))
    name = str(data.get("input") or "")
    if folder is None or not name or Path(name).name != name or not name.endswith((".md", ".txt")):
        return None
    f = folder / name
    return f if f.is_file() else None
