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


def _who_matches(who, persona_id: str, teams: list[str], bundle_id: str) -> bool:
    """who: all | team (eigenes Bundle) | team:<glob> (hat ein Team wie <glob>)
    | no_team:<glob> (hat kein Team wie <glob>) | [persona-ids]"""
    if isinstance(who, list):
        return persona_id in who
    who = str(who or "all")
    if who == "all":
        return True
    if who == "team":
        return bundle_id in teams
    if who.startswith("team:"):
        return any(fnmatch.fnmatch(t, who[5:]) for t in teams)
    if who.startswith("no_team:"):
        return not any(fnmatch.fnmatch(t, who[8:]) for t in teams)
    return False  # unbekannter Wert -> Regel greift nicht (sicher)


def _rules(persona_id: str | None, bundle_id: str) -> list[dict] | None:
    """Alle Regeln, die für Persona + Bundle gelten. None = unbekannte Persona."""
    p = personas().get(persona_id or "")
    if not p:
        return None
    teams = p.get("teams") or []
    out = []
    for rule in policy().get("rules", []) or []:
        if fnmatch.fnmatch(bundle_id, str(rule.get("bundles", ""))) and \
                _who_matches(rule.get("who", "all"), persona_id, teams, bundle_id):
            lv = rule.get("levels", [])
            out.append({**rule, "levels": ALL_LEVELS if lv == "all" else list(lv)})
    return out


def _excluded(rule: dict, concept) -> bool:
    ctype = str(concept.meta.get("type", ""))
    if ctype in (rule.get("exclude_types") or []):
        return True
    return any(fnmatch.fnmatch(concept.id, g) for g in rule.get("exclude_paths") or [])


def allowed_levels(persona_id: str | None, bundle_id: str) -> tuple[list[str], str]:
    """Erlaubte Stufen je Bundle (für Katalog-Anzeige) + Begründung inkl. Ausnahmen."""
    rules = _rules(persona_id, bundle_id)
    if rules is None:
        return [], "unbekannte oder keine Persona"
    levels = {lv for r in rules for lv in r["levels"]}
    reasons = []
    for r in rules:
        txt = r.get("reason", "")
        if r.get("exclude_types"):
            txt += f" (ohne {', '.join(r['exclude_types'])})"
        if txt:
            reasons.append(txt)
    return [lv for lv in ALL_LEVELS if lv in levels], " / ".join(reasons) or "keine passende Regel"


def can_read(persona_id: str | None, concept) -> tuple[bool, str]:
    """Entscheidung für EIN Konzept: erlaubt, wenn mindestens eine Regel es freigibt."""
    rules = _rules(persona_id, concept.bundle)
    if rules is None:
        return False, "unbekannte oder keine Persona"
    blocked_by = None
    for r in rules:
        if concept.sensitivity not in r["levels"]:
            continue
        if _excluded(r, concept):
            blocked_by = r
            continue
        return True, r.get("reason", "")
    if blocked_by:
        return False, f"{concept.meta.get('type', 'Konzept')} ausgenommen: {blocked_by.get('exclude_reason', 'Ausnahme der Policy')}"
    if not rules:
        return False, f"keine Regel für {concept.bundle}"
    return False, f"{concept.sensitivity} in {concept.bundle} nicht erlaubt"


def can_edit(persona_id: str | None, concept) -> tuple[bool, str]:
    """Darf die Persona dieses Konzept ändern? Regeln aus policy.yaml → edit (Standard: nur lesen)."""
    ok, why = can_read(persona_id, concept)
    if not ok:
        return False, why
    p = personas().get(persona_id or "") or {}
    for rule in policy().get("edit", []) or []:
        if fnmatch.fnmatch(concept.bundle, str(rule.get("bundles", ""))) and \
                _who_matches(rule.get("who", "team"), persona_id, p.get("teams") or [], concept.bundle):
            return True, rule.get("reason", "")
    return False, f"nur lesen: {concept.bundle} wird von einem anderen Team gepflegt"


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
