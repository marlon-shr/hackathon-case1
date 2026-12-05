"""Tokenvorhersage: Wie viele Tokens braucht ein Lauf mit den gewählten Bundles?

Ohne KI-Aufruf, nur aus Messwerten:
1. Messen: OpenCode speichert jede Antwort mit Token-Zahlen und Kosten in seiner SQLite-Datenbank
   (~/.local/share/opencode/opencode.db). Nach jedem erfolgreichen Lauf aus der Oberfläche lesen wir
   die Zahlen für das Zeitfenster des Laufs aus (nur lesend) und legen sie in .state/token-laeufe.json ab.
   Startwerte stammen aus den Prüfläufen T3/T5 (evidence/token-messungen.json, erzeugt mit
   `python solution/ui/tokens.py --seed`).
2. Vorhersagen: Der Agent kann nur lesen, was die Persona in den verbundenen Bundles sehen darf.
   Deshalb rechnen wir mit dem sichtbaren Wissensumfang (Zeichen / 4 ≈ Tokens, grobe Faustregel)
   und legen durch die Messungen eine Gerade „Grundlast + Tokens je Token Wissen“ (siehe _fit) –
   getrennt für Angebot (Skill-Lauf) und Frage (Chat). Spanne = größte Abweichung, mindestens ±15 %.

Verarbeitete Tokens = Eingabe + Ausgabe + Reasoning + Cache-Lesen + Cache-Schreiben. Der Großteil
ist Cache-Lesen (der Agent schickt seinen Verlauf bei jedem Schritt erneut) und ist deshalb billig;
die Kosten kommen direkt von OpenRouter (Feld „cost“ in der Datenbank, USD).
"""
from __future__ import annotations

import json
import os
import sqlite3
import statistics
import sys
import time
from datetime import datetime
from pathlib import Path

SOLUTION_DIR = Path(__file__).resolve().parents[1]
REPO_DIR = SOLUTION_DIR.parent
SEED_FILE = SOLUTION_DIR / "evidence" / "token-messungen.json"
STATE_FILE = Path(os.environ.get("KB_STATE_DIR", SOLUTION_DIR / ".state")) / "token-laeufe.json"
CHARS_PER_TOKEN = 4
TASKS = ("angebot", "frage")


def _db_path() -> Path:
    return Path(os.getenv("OPENCODE_DB") or Path.home() / ".local" / "share" / "opencode" / "opencode.db")


def _connect() -> sqlite3.Connection | None:
    path = _db_path()
    if not path.exists():
        return None
    try:
        return sqlite3.connect(f"file:{path.as_posix()}?mode=ro", uri=True, timeout=2)
    except sqlite3.Error:
        return None


def _same_dir(a: str) -> bool:
    return a.replace("\\", "/").rstrip("/").lower() == REPO_DIR.as_posix().rstrip("/").lower()


# ---------------------------------------------------------------- Messen (OpenCode-Datenbank)

def _sum(rows) -> dict | None:
    tot = {"input": 0, "output": 0, "reasoning": 0, "cache_read": 0, "cache_write": 0, "cost": 0.0, "steps": 0}
    model = None
    for (data,) in rows:
        try:
            d = json.loads(data)
        except ValueError:
            continue
        tk = d.get("tokens")
        if d.get("role") != "assistant" or not tk:
            continue
        cache = tk.get("cache") or {}
        tot["input"] += tk.get("input", 0)
        tot["output"] += tk.get("output", 0)
        tot["reasoning"] += tk.get("reasoning", 0)
        tot["cache_read"] += cache.get("read", 0)
        tot["cache_write"] += cache.get("write", 0)
        tot["cost"] += float(d.get("cost") or 0)
        tot["steps"] += 1
        model = d.get("modelID") or model
    tot["total"] = sum(tot[k] for k in ("input", "output", "reasoning", "cache_read", "cache_write"))
    tot["model"] = model
    return tot if tot["total"] else None


def measure_window(start: float, end: float) -> dict | None:
    """Tokens aller Agent-Antworten im Repo-Ordner zwischen start und end (Unix-Sekunden)."""
    db = _connect()
    if not db:
        return None
    try:
        sids = [sid for sid, d in db.execute("SELECT id, directory FROM session") if _same_dir(d or "")]
        if not sids:
            return None
        q = (f"SELECT data FROM message WHERE session_id IN ({','.join('?' * len(sids))}) "
             f"AND time_created BETWEEN ? AND ?")
        return _sum(db.execute(q, (*sids, int(start * 1000), int(end * 1000))))
    except sqlite3.Error:
        return None
    finally:
        db.close()


def measure_session_before(ts: float, max_gap: float = 120) -> dict | None:
    """Tokens der letzten OpenCode-Sitzung, die kurz vor ts begann (für Läufe ohne genaue Startzeit)."""
    db = _connect()
    if not db:
        return None
    try:
        rows = db.execute("SELECT s.id, s.directory, MIN(m.time_created) FROM session s JOIN message m "
                          "ON m.session_id = s.id GROUP BY s.id").fetchall()
        cand = [(t0, sid) for sid, d, t0 in rows if _same_dir(d or "") and ts - max_gap <= t0 / 1000 <= ts]
        if not cand:
            return None
        sid = max(cand)[1]
        return _sum(db.execute("SELECT data FROM message WHERE session_id = ?", (sid,)))
    except sqlite3.Error:
        return None
    finally:
        db.close()


# ---------------------------------------------------------------- Wissensumfang je Bundle

def knowledge(platform, persona: str | None, can_read) -> dict[str, int]:
    """{bundle_id: Tokens}, die die Persona in diesem Bundle lesen darf (Zeichen / 4)."""
    out: dict[str, int] = {}
    for b in platform.bundles.values():
        chars = sum(len(c.body) + len(c.title) for c in b.concepts.values() if can_read(persona, c)[0])
        out[b.id] = chars // CHARS_PER_TOKEN
    return out


# ---------------------------------------------------------------- Ablage

def _read(path: Path) -> list[dict]:
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        return data if isinstance(data, list) else []
    except (OSError, ValueError):
        return []


def samples(task: str | None = None) -> list[dict]:
    rows = _read(SEED_FILE) + _read(STATE_FILE)
    return [r for r in rows if (task is None or r.get("task") == task) and r.get("knowledge", 0) > 0
            and r.get("total", 0) > 0]


def record(task: str, meta: dict, start: float, end: float) -> dict | None:
    """Misst einen fertigen Lauf nach und speichert ihn. meta: persona, bundles, knowledge."""
    m = measure_window(start - 1, end + 5)
    if not m or not meta.get("knowledge"):
        return None
    row = {"task": task, "persona": meta.get("persona"), "bundles": meta.get("bundles", []),
           "knowledge": meta["knowledge"], "seconds": int(end - start), "source": "Oberfläche",
           "date": datetime.fromtimestamp(start).isoformat(timespec="seconds"), **m}
    try:
        STATE_FILE.parent.mkdir(parents=True, exist_ok=True)
        STATE_FILE.write_text(json.dumps(_read(STATE_FILE) + [row], ensure_ascii=False, indent=1), encoding="utf-8")
    except OSError:
        return None
    return row


# ---------------------------------------------------------------- Vorhersage

def _fit(rows: list[dict]) -> tuple[float, float]:
    """(Grundlast, Tokens je Token Wissen). Mit mindestens zwei verschiedenen Wissensgrößen eine
    Gerade (kleinste Quadrate) – der Skill-Ablauf kostet auch mit wenig Wissen etwas. Sonst
    (oder wenn die Gerade unplausibel wird) rein proportional über den Median der Verhältnisse."""
    xs, ys = [r["knowledge"] for r in rows], [r["total"] for r in rows]
    if len(set(xs)) >= 2:
        mx, my = statistics.mean(xs), statistics.mean(ys)
        slope = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs)
        base = my - slope * mx
        if slope > 0 and base >= 0:
            return base, slope
    return 0.0, statistics.median(y / x for x, y in zip(xs, ys))


def predict(task: str, knowledge_tokens: int, model: str | None = None) -> dict | None:
    """{tokens, lo, hi, cost, cost_lo, cost_hi, seconds, n, same_model} oder None ohne Messwerte.
    Bevorzugt Messungen mit demselben Modell; gibt es keine, alle (dann same_model=False).
    Spanne: größte Abweichung der Messungen von der Kurve, mindestens ±15 %."""
    rows = samples(task)
    if not rows or knowledge_tokens <= 0:
        return None
    short = model.split("/", 1)[1] if model and model.startswith("openrouter/") else model
    same = [r for r in rows if short and r.get("model") == short]
    rows = same or rows
    base, slope = _fit(rows)
    factors = [r["total"] / (base + slope * r["knowledge"]) for r in rows]
    mid = base + slope * knowledge_tokens
    lo, hi = mid * min(min(factors), 0.85), mid * max(max(factors), 1.15)
    usd = sum(r.get("cost", 0) for r in rows) / sum(r["total"] for r in rows)
    sec = statistics.median(r.get("seconds", 0) / r["total"] for r in rows)
    return {"tokens": int(mid), "lo": int(lo), "hi": int(hi), "cost": mid * usd, "cost_lo": lo * usd,
            "cost_hi": hi * usd, "seconds": int(mid * sec), "n": len(rows), "same_model": bool(same),
            "base": int(base), "slope": slope}


def fmt(n: float, lang: str = "DE") -> str:
    """1_234_567 -> '1,2 Mio.' / '1.2M' · 85_000 -> '85 Tsd.' / '85k'"""
    de = lang == "DE"
    if n >= 1e6:
        s, unit = f"{n / 1e6:.1f}", " Mio." if de else "M"
    elif n >= 1e3:
        s, unit = f"{n / 1e3:.0f}", " Tsd." if de else "k"
    else:
        s, unit = f"{n:.0f}", ""
    return (s.replace(".", ",") if de else s) + unit


def fmt_usd(x: float, lang: str = "DE") -> str:
    s = f"{x:.2f}" if x >= 0.1 else f"{x:.3f}"
    return f"{s.replace('.', ',') if lang == 'DE' else s} $"


# ---------------------------------------------------------------- Startwerte aus den Prüfläufen

def seed() -> list[dict]:
    """Liest die Prüfläufe T3/T5 (lauf.json) und misst ihre Tokens in der OpenCode-Datenbank nach."""
    sys.path.insert(0, str(SOLUTION_DIR))
    from kb import access  # noqa: E402
    from kb.registry import get_platform  # noqa: E402
    platform = get_platform()
    rows = []
    for task, pattern in (("angebot", "T5/*/lauf.json"), ("frage", "T3/*/lauf.json")):
        for f in sorted((SOLUTION_DIR / "evidence").glob(pattern)):
            meta = json.loads(f.read_text(encoding="utf-8"))
            if meta.get("rueckgabe") != 0:
                continue
            log = _read(f.parent / "access-log.json")
            persona = meta.get("persona") or (log[0].get("persona") if log else None)
            if meta.get("start"):
                start = datetime.fromisoformat(meta["start"]).timestamp()
                m = measure_window(start - 1, start + meta.get("sekunden", 0) + 5)
            elif log:   # T3: keine Startzeit, aber der erste Werkzeugaufruf liegt kurz nach dem Start
                start = datetime.fromisoformat(log[0]["ts"]).timestamp()
                m = measure_session_before(start + 1)
            else:
                continue
            if not m:
                print(f"  keine Messung für {f.parent.name}")
                continue
            kn = knowledge(platform, persona, access.can_read)
            rows.append({"task": task, "persona": persona, "bundles": meta["bundles"],
                         "knowledge": sum(kn.get(b, 0) for b in meta["bundles"]),
                         "seconds": meta.get("sekunden", 0), "source": f.parent.relative_to(SOLUTION_DIR).as_posix(),
                         "date": datetime.fromtimestamp(start).isoformat(timespec="seconds"), **m})
            print(f"  {task:8} {f.parent.name:28} Wissen {rows[-1]['knowledge']:>7} · "
                  f"verarbeitet {m['total']:>9} · {m['cost']:.3f} $")
    SEED_FILE.write_text(json.dumps(rows, ensure_ascii=False, indent=1), encoding="utf-8")
    return rows


if __name__ == "__main__":
    if "--seed" in sys.argv:
        print(f"{len(seed())} Läufe nach {SEED_FILE}")
    else:
        for task in TASKS:
            print(task, len(samples(task)), "Messungen")
