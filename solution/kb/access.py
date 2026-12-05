"""Zugriffsschicht: wer darf welche sensitivity welches Bundles sehen.

Regeln stehen ausschließlich in policy.yaml (Datenänderung, keine Codeänderung).
Standard ist VERWEIGERN: unbekannte Persona, kein passender Eintrag -> kein Zugriff.
Jede Entscheidung landet im Access-Log (.state/access_log.jsonl).
"""
from __future__ import annotations

import fnmatch
import json
from datetime import datetime

import yaml

from .registry import SOLUTION_DIR
from .session import STATE_DIR

POLICY_FILE = SOLUTION_DIR / "policy.yaml"
LOG_FILE = STATE_DIR / "access_log.jsonl"
ALL_LEVELS = ["public", "internal", "confidential"]

_cache: dict = {"mtime": None, "policy": {}}


def policy() -> dict:
    try:
        m = POLICY_FILE.stat().st_mtime
    except OSError:
        return {}
    if m != _cache["mtime"]:
        _cache["policy"] = yaml.safe_load(POLICY_FILE.read_text(encoding="utf-8")) or {}
        _cache["mtime"] = m
    return _cache["policy"]


def personas() -> dict[str, dict]:
    return policy().get("personas", {}) or {}


def allowed_levels(persona_id: str | None, bundle_id: str) -> tuple[list[str], str]:
    """Erlaubte Stufen + Begründung. Vereinigung aller passenden Regeln."""
    p = personas().get(persona_id or "")
    if not p:
        return [], "unbekannte oder keine Persona"
    teams = p.get("teams") or []
    levels: set[str] = set()
    reasons = []
    for rule in policy().get("rules", []) or []:
        if not fnmatch.fnmatch(bundle_id, str(rule.get("bundles", ""))):
            continue
        who = rule.get("who", "all")
        if who == "team" and bundle_id not in teams:
            continue
        if isinstance(who, list) and persona_id not in who:
            continue
        lv = rule.get("levels", [])
        lv = ALL_LEVELS if lv == "all" else lv
        if not set(lv) <= levels:
            levels |= set(lv)
            reasons.append(rule.get("reason", ""))
    ordered = [lv for lv in ALL_LEVELS if lv in levels]
    return ordered, " / ".join(r for r in reasons if r) or "keine passende Regel"


def can_read(persona_id: str | None, bundle_id: str, sensitivity: str) -> tuple[bool, str]:
    levels, reason = allowed_levels(persona_id, bundle_id)
    if sensitivity in levels:
        return True, reason
    return False, f"{sensitivity} in {bundle_id} nicht erlaubt ({reason})"


def log(session: dict, action: str, uid: str, allowed: bool, reason: str = "", query: str = ""):
    STATE_DIR.mkdir(parents=True, exist_ok=True)
    entry = {
        "ts": datetime.now().isoformat(timespec="seconds"),
        "session": session.get("session_id"), "persona": session.get("persona"),
        "action": action, "concept": uid, "decision": "allowed" if allowed else "denied",
        "reason": reason,
    }
    if query:
        entry["query"] = query
    with LOG_FILE.open("a", encoding="utf-8") as f:
        f.write(json.dumps(entry, ensure_ascii=False) + "\n")


def read_log(session_id: str | None = None) -> list[dict]:
    if not LOG_FILE.exists():
        return []
    out = []
    for line in LOG_FILE.read_text(encoding="utf-8").splitlines():
        try:
            e = json.loads(line)
        except json.JSONDecodeError:
            continue
        if session_id is None or e.get("session") == session_id:
            out.append(e)
    return out
