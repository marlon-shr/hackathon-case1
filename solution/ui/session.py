"""Personas aus policy.yaml lesen und session.json schreiben (nur Oberfläche).

Personas stehen ausschließlich in der Policy-Datei, nie im Code. Der MCP-Server
liest session.json bei jedem Aufruf – deshalb wird sie atomar geschrieben.
"""
from __future__ import annotations

import json
import os
import uuid
from pathlib import Path

import yaml

SOLUTION_DIR = Path(__file__).resolve().parent.parent
POLICY_FILE = Path(os.getenv("POLICY_FILE") or SOLUTION_DIR / "config" / "policy.yaml")
SESSION_FILE = Path(os.getenv("SESSION_FILE") or SOLUTION_DIR / "session.json")


class PolicyError(Exception):
    """Policy fehlt oder ist nicht lesbar – wird in der Oberfläche als Hinweis gezeigt."""


def load_personas() -> list[dict]:
    """Liefert [{id, name, team, role}] – tolerant gegenüber Liste oder Dict in der YAML."""
    if not POLICY_FILE.exists():
        raise PolicyError(f"Keine Zugriffsrichtlinie gefunden ({POLICY_FILE.name}).")
    try:
        data = yaml.safe_load(POLICY_FILE.read_text(encoding="utf-8")) or {}
    except (OSError, yaml.YAMLError) as exc:
        raise PolicyError(f"Zugriffsrichtlinie nicht lesbar: {exc}") from exc
    raw = data.get("personas") if isinstance(data, dict) else None
    if isinstance(raw, dict):
        raw = [dict(v or {}, id=v.get("id", k) if isinstance(v, dict) else k) for k, v in raw.items()]
    personas = []
    for p in raw or []:
        if not isinstance(p, dict):
            continue
        pid = p.get("id") or p.get("name")
        if not pid:
            continue
        personas.append({
            "id": str(pid),
            "name": str(p.get("name") or p.get("display_name") or pid),
            "team": p.get("team") or p.get("account") or "",
            "role": p.get("role") or "",
        })
    if not personas:
        raise PolicyError("Die Zugriffsrichtlinie enthält keine Personas.")
    return personas


def new_session_id() -> str:
    return uuid.uuid4().hex[:12]


def write_session(session: dict) -> None:
    """Schreibt {session_id, persona, bundles[]} atomar nach session.json."""
    payload = {
        "session_id": session.get("session_id"),
        "persona": session.get("persona"),
        "bundles": sorted(session.get("bundles") or []),
    }
    tmp = SESSION_FILE.with_suffix(".json.tmp")
    tmp.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    os.replace(tmp, SESSION_FILE)
