"""Angebote verwalten: die vier Ergebnisse A–D eines Laufs gelten als EIN Angebot.

Aktuelles Angebot = Dateien direkt im Ausgabeordner der Persona (dort schreibt der Agent über save_result).
Archiv = ausgaben/<persona>/archiv/<zeitstempel>-<name>/ mit denselben Dateien und angebot.json (Name, Zeiten).
Nur Dateioperationen, keine KI. Jede ID wird geprüft, damit kein Pfad aus dem Archivordner hinausführt.
"""
from __future__ import annotations

import json
import re
import shutil
from datetime import datetime
from pathlib import Path

FILES = ("A-praesentation.html", "B-bid-note.md", "C-quellenkarte.md", "D-denkschritte.md")
META = "angebot.json"
ARCHIV = "archiv"
_ID_RE = re.compile(r"\d{8}-\d{6}(-[a-z0-9-]{1,40})?")


def _meta(folder: Path) -> dict:
    try:
        data = json.loads((folder / META).read_text(encoding="utf-8"))
        return data if isinstance(data, dict) else {}
    except (OSError, json.JSONDecodeError):
        return {}


def _write_meta(folder: Path, data: dict) -> None:
    folder.mkdir(parents=True, exist_ok=True)
    (folder / META).write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")


def _files(folder: Path) -> list[Path]:
    return [folder / f for f in FILES if (folder / f).is_file()]


def _created(files: list[Path]) -> datetime:
    return datetime.fromtimestamp(max(f.stat().st_mtime for f in files))


def _slug(name: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")[:40]


def clean_name(name: str) -> str:
    return re.sub(r"\s+", " ", str(name or "")).strip()[:80]


def default_name(when: datetime) -> str:
    return f"Angebot vom {when:%d.%m. %H:%M}"


def current(out_dir: Path) -> dict | None:
    """Aktuelles Angebot oder None, wenn noch kein Ergebnis existiert."""
    files = _files(out_dir)
    if not files:
        return None
    when = _created(files)
    return {"name": _meta(out_dir).get("name") or default_name(when), "created": when, "n": len(files)}


def rename(out_dir: Path, name: str) -> None:
    name = clean_name(name)
    if not name:
        raise ValueError("Der Name darf nicht leer sein.")
    _write_meta(out_dir, {**_meta(out_dir), "name": name})


def start_new(out_dir: Path, name: str = "") -> str | None:
    """Vor einem neuen Lauf: altes Angebot ins Archiv (nichts geht verloren), Name für das neue merken.
    Rückgabe: Name des archivierten Angebots oder None."""
    archived = archive(out_dir) if current(out_dir) else None
    (out_dir / META).unlink(missing_ok=True)
    if clean_name(name):
        _write_meta(out_dir, {"name": clean_name(name)})
    return archived


def archive(out_dir: Path) -> str:
    """Aktuelles Angebot ins Archiv verschieben. Rückgabe: sein Name."""
    cur = current(out_dir)
    if not cur:
        raise ValueError("Es gibt kein Angebot zum Archivieren.")
    target = out_dir / ARCHIV / f"{datetime.now():%Y%m%d-%H%M%S}-{_slug(cur['name']) or 'angebot'}"
    target.mkdir(parents=True, exist_ok=False)
    for f in _files(out_dir):
        shutil.move(str(f), target / f.name)
    _write_meta(target, {**_meta(out_dir), "name": cur["name"], "created": cur["created"].isoformat(timespec="seconds"),
                         "archived": datetime.now().isoformat(timespec="seconds")})
    (out_dir / META).unlink(missing_ok=True)
    return cur["name"]


def delete_current(out_dir: Path) -> str:
    cur = current(out_dir)
    if not cur:
        raise ValueError("Es gibt kein Angebot zum Löschen.")
    for f in _files(out_dir):
        f.unlink()
    (out_dir / META).unlink(missing_ok=True)
    return cur["name"]


def _archived_dir(out_dir: Path, aid: str) -> Path:
    if not _ID_RE.fullmatch(str(aid or "")):
        raise ValueError("Unbekannter Archiveintrag.")
    folder = out_dir / ARCHIV / aid
    if not folder.is_dir():
        raise ValueError("Der Archiveintrag existiert nicht mehr.")
    return folder


def archived(out_dir: Path) -> list[dict]:
    """Archivierte Angebote, neueste zuerst."""
    root = out_dir / ARCHIV
    items = []
    for folder in sorted(root.iterdir(), reverse=True) if root.is_dir() else []:
        files = _files(folder)
        if not folder.is_dir() or not _ID_RE.fullmatch(folder.name) or not files:
            continue
        meta = _meta(folder)
        items.append({"id": folder.name, "name": meta.get("name") or default_name(_created(files)),
                      "created": _created(files), "n": len(files)})
    return items


def restore(out_dir: Path, aid: str) -> str | None:
    """Archiviertes Angebot wieder aktuell machen; das bisher aktuelle kommt vorher ins Archiv.
    Rückgabe: Name des dabei archivierten Angebots oder None."""
    folder = _archived_dir(out_dir, aid)
    swapped = archive(out_dir) if current(out_dir) else None
    meta = _meta(folder)
    for f in _files(folder):
        shutil.move(str(f), out_dir / f.name)
    shutil.rmtree(folder)
    _write_meta(out_dir, {"name": meta.get("name", "")} if meta.get("name") else {})
    return swapped


def delete_archived(out_dir: Path, aid: str) -> str:
    folder = _archived_dir(out_dir, aid)
    name = _meta(folder).get("name") or aid
    shutil.rmtree(folder)
    return name
