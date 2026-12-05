"""Gemeinsamer Zustand zwischen Oberfläche und Agent-Werkzeugen.

Die Oberfläche schreibt Persona + ausgewählte Bundles in .state/session.json,
der MCP-Server liest die Datei bei JEDEM Werkzeugaufruf neu.
=> Auswahl ändern wirkt sofort in der nächsten Antwort, ohne Neustart/Config.
Persona kommt nie vom Agenten (kein Parameter in den Werkzeugen).
"""
from __future__ import annotations

import json
import os
import uuid
from datetime import datetime
from pathlib import Path

from .registry import SOLUTION_DIR

STATE_DIR = Path(os.environ.get("KB_STATE_DIR", SOLUTION_DIR / ".state"))
SESSION_FILE = STATE_DIR / "session.json"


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


def set_selected(bundle_ids: list[str]) -> dict:
    data = load()
    data["selected"] = sorted(set(bundle_ids))
    return save(data)


def connect(bundle_id: str) -> dict:
    data = load()
    return set_selected(data["selected"] + [bundle_id])


def disconnect(bundle_id: str) -> dict:
    data = load()
    return set_selected([b for b in data["selected"] if b != bundle_id])
