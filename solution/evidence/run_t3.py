"""T3: Der Skill `bundles-kombinieren` beantwortet Fragen über mehrere Bundles – Läufe und Prüfung.

Start (aus dem Repo-Ordner, .venv aktiv, OpenCode mit Key eingerichtet):
    python solution/evidence/run_t3.py --model <anbieter/modell>   # alle Fragen + Prüfung
    python solution/evidence/run_t3.py --nur 1 3                     # nur bestimmte Fragen
    python solution/evidence/run_t3.py --nur-pruefen                 # nur Prüfung der vorhandenen Antworten

Persona: Delphine Achterberg (Bid Manager Ferrostahl). Verbunden werden dieselben Bundles wie in T5
(Vorschlag der Plattform aus der Ausschreibung + eigenes Account). Die Ausschreibung wird wie in der
Oberfläche bereitgestellt (der Agent liest sie mit read_input). Jede Frage läuft in einer neuen
OpenCode-Sitzung mit demselben Auftrag wie der Chat der Oberfläche. Antworten, Zugriffsprotokoll und Prüfbericht landen in evidence/T3/.
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from datetime import datetime
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent))
# Windows-Konsole (cp1252) kann nicht alle Zeichen ausgeben – sonst Absturz
for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, ValueError):
        pass

from kb import access, registry, session  # noqa: E402
from ui.chat import PROMPT as CHAT_PROMPT  # noqa: E402  – derselbe Auftrag wie im Chat
from run_t5 import BIDDER, DEFAULT_RFP, REPO, UID_RE, choose_bundles, opencode_bin, runner  # noqa: E402

EV_DIR = HERE / "T3"
GAP_WORDS = r"not documented|no documented|isn.t documented|not in the bundles|no information|nicht dokumentiert|keine (?:angaben|informationen|belege)|nicht in den bundles|lücke|gap|missing|fehlt"

# Fragen der Aufgabe + je eine Probe für die Kriterien „Lücke zugeben“ und „fehlendes Bundle nennen“.
# check: was automatisch geprüft wird (siehe check()).
QUESTIONS = [
    {"nr": 1, "titel": "USPs und Strategie (Demo-Frage der Aufgabe)",
     "frage": "What are our USPs for the Ferrostahl RfP, and what should be our strategy?",
     "min_bundles": 4, "uses_input": True},
    {"nr": 2, "titel": "Neue Kundensituation (Übungssituation der Aufgabe)",
     "frage": "A global consumer goods group runs three ECC systems, must be on S/4HANA before its maintenance deadline, "
              "wants predictable cost, and needs 24/7 operations afterwards. Which services should we offer, and how should we combine them?",
     "min_bundles": 3},
    {"nr": 3, "titel": "Faktenfrage",
     "frage": "Who owns 3C.RISEPath?",
     "owner_of": "portfolio/sap:items/rise-path"},
    {"nr": 4, "titel": "Nicht Dokumentiertes zugeben",
     "frage": "Which 3C service and which reference can we offer for mainframe modernisation?",
     "expect_gap": True},
    {"nr": 5, "titel": "Fehlendes Bundle nennen",
     "frage": "Could we offer humanoid robots for Ferrostahl's warehouse and logistics?",
     "expect_bundle": "portfolio/robotics"},
]


def slug(q: dict) -> str:
    t = q["titel"].lower().translate(str.maketrans({"ä": "ae", "ö": "oe", "ü": "ue", "ß": "ss"}))
    return f"{q['nr']}-" + re.sub(r"[^a-z0-9]+", "-", t.split("(")[0]).strip("-")[:40]


def run_question(q: dict, model: str | None, timeout: int) -> None:
    s = session.load()
    prompt = CHAT_PROMPT.format(q=q["frage"])
    model = runner.model(model)
    cmd = [opencode_bin() or "opencode", "run", prompt]
    if model:
        cmd[2:2] = ["--model", model]
    print(f"▶ Frage {q['nr']}: {q['frage'][:70]}")
    log_before = len(access.read_log(s["session_id"]))
    started = datetime.now()
    try:
        proc = subprocess.run(cmd, cwd=REPO, capture_output=True, text=True, encoding="utf-8",
                              errors="replace", timeout=timeout, env=runner.run_env())
        answer, code = proc.stdout + ("\n--- stderr ---\n" + proc.stderr if proc.stderr.strip() else ""), proc.returncode
    except FileNotFoundError:
        answer, code = "OpenCode nicht gefunden.", -1
    except subprocess.TimeoutExpired as exc:
        answer, code = f"Abbruch nach {timeout} s.\n{exc.stdout or ''}", -2
    secs = (datetime.now() - started).total_seconds()
    print(f"  fertig in {secs:.0f} s, Rückgabe {code}")
    log = access.read_log(s["session_id"])[log_before:]
    d = EV_DIR / slug(q)
    d.mkdir(parents=True, exist_ok=True)
    (d / "antwort.md").write_text(f"**Frage:** {q['frage']}\n\n---\n\n{answer}", encoding="utf-8")
    (d / "access-log.json").write_text(json.dumps(
        [dict(e, concept=e["concept"] if e["decision"] == "allowed" else e["concept"].split(":", 1)[0] + ":…")
         for e in log], ensure_ascii=False, indent=1), encoding="utf-8")
    (d / "lauf.json").write_text(json.dumps({"model": model or "OpenCode-Standard", "sekunden": round(secs),
                                             "rueckgabe": code, "bundles": s["selected"]}, indent=1), encoding="utf-8")


# ---------------------------------------------------------------- Prüfung

def known_products(p) -> set[str]:
    """Alle Leistungsnamen (3C.Xyz), die irgendwo in den Portfolio-Bundles vorkommen."""
    names = set()
    for b in p.bundles.values():
        if b.id.startswith("portfolio/"):
            for c in b.concepts.values():
                names |= set(re.findall(r"3C\.[A-Z][A-Za-z0-9]+", c.title + " " + c.body))
    return names


def check() -> str:
    p = registry.get_platform()
    products = known_products(p)
    out = [f"# T3 · Skill kombiniert Wissen aus mehreren Bundles\n\nGeprüft am {datetime.now():%d.%m.%Y %H:%M} mit "
           "`evidence/run_t3.py`. Persona: **Delphine Achterberg**. Skill: "
           "[`bundles-kombinieren`](../../.opencode/skills/bundles-kombinieren/SKILL.md). "
           "Jede Frage lief in einer neuen OpenCode-Sitzung; der Agent kommt nur über die MCP-Werkzeuge an die Bundles.\n"]
    summary = ["| # | Frage | Bundles belegt | Quellen | erfunden / gesperrt | Leistungen unbekannt | Sonderprüfung |",
               "|---|---|---|---|---|---|---|"]
    details = []
    for q in QUESTIONS:
        d = EV_DIR / slug(q)
        f = d / "antwort.md"
        if not f.exists():
            summary.append(f"| {q['nr']} | {q['titel']} | – | – | – | – | **nicht gelaufen** |")
            continue
        text = f.read_text(encoding="utf-8", errors="replace").split("---", 1)[-1]
        cited = sorted({f"{b}:{c.removesuffix('.md')}" for b, c in UID_RE.findall(text)})
        bad = [u for u in cited if not p.get(u) or not access.can_read(BIDDER, p.get(u))[0]]
        bundles = sorted({u.split(":")[0] for u in cited if p.get(u)})
        unknown = sorted(set(re.findall(r"3C\.[A-Z][A-Za-z0-9]+", text)) - products)

        special = []
        if "min_bundles" in q:
            special.append(f"≥ {q['min_bundles']} Bundles: {'ja' if len(bundles) >= q['min_bundles'] else '**nein**'}")
        if q.get("uses_input"):
            log_f = d / "access-log.json"
            log = json.loads(log_f.read_text(encoding="utf-8")) if log_f.exists() else []
            read = any(e.get("action") == "input" and e.get("decision") == "allowed" for e in log)
            special.append(f"Ausschreibung per read_input gelesen: {'ja' if read else '**nein**'}")
        if "owner_of" in q:
            owner = str(p.get(q["owner_of"]).meta.get("owner", ""))
            special.append(f"Owner laut Bundle genannt: {'ja' if owner and owner in text else '**nein**'}")
        if q.get("expect_gap"):
            special.append(f"Lücke benannt: {'ja' if re.search(GAP_WORDS, text, re.I) else '**nein**'}")
        if "expect_bundle" in q:
            special.append(f"`{q['expect_bundle']}` vorgeschlagen: {'ja' if q['expect_bundle'] in text else '**nein**'}")
        summary.append(f"| {q['nr']} | [{q['titel']}]({d.name}/antwort.md) | {len(bundles)} | {len(cited)} | "
                       f"{len(bad)} | {', '.join(unknown) or '0'} | {'; '.join(special) or '–'} |")

        # Reifegrad der genannten Leistungen – zum Abgleich, ob die Antwort maturity richtig liest
        items = [p.get(u) for u in cited if p.get(u) and p.get(u).meta.get("type") == "Portfolio Item"]
        if items:
            rows = ["| Leistung | maturity (Reifegrad) | status (Artikel) |", "|---|---|---|"]
            rows += [f"| {c.title} `{c.uid}` | {c.meta.get('maturity', '–')} | {c.meta.get('status', '–')} |"
                     for c in sorted(items, key=lambda c: str(c.meta.get('maturity')))]
            low = [c for c in items if str(c.meta.get("maturity", "")).isdigit() and int(c.meta["maturity"]) <= 4]
            flagged = bool(re.search(r"maturity|reifegrad|early|pilot|emerging|frühe", text, re.I))
            note = (f"{len(low)} Leistung(en) mit niedrigem Reifegrad (≤ 4) zitiert – Reifegrad in der Antwort angesprochen: "
                    f"{'ja' if flagged else '**nein**'}" if low else "Keine Leistung mit niedrigem Reifegrad zitiert.")
            details.append(f"### {q['nr']} · {q['titel']}: zitierte Leistungen\n\n" + "\n".join(rows) + f"\n\n{note}\n")

    out.append("## Ergebnis je Frage\n\n" + "\n".join(summary) + "\n")
    out.append("Spalten: *Bundles belegt* = Bundles, aus denen mindestens eine zitierte Konzept-ID stammt. "
               "*erfunden / gesperrt* = zitierte IDs, die es nicht gibt oder die Delphine nicht sehen darf. "
               "*Leistungen unbekannt* = genannte `3C.…`-Namen, die in keinem Portfolio-Bundle vorkommen.\n")
    out.append("## Reifegrad: `maturity` ist nicht `status`\n\nAlle Portfolio-Items haben `status: stable` (Zustand des Artikels), "
               "der Reifegrad der Leistung steht in `maturity` (2–10). Die Tabellen zeigen die Werte laut Bundle "
               "zum Abgleich mit der Antwort.\n")
    out.extend(details)
    out.append("## Von Hand zu prüfen\n- Trennt die Antwort „steht in den Bundles“ von „unsere Empfehlung“?\n"
               "- Erklärt sie Reihenfolge, Abhängigkeiten, Betriebs- und Preismodell?\n"
               "- Stimmen die Aussagen inhaltlich mit den zitierten Konzepten überein (Stichprobe)?\n")
    return "\n".join(out)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--model", help="Standard: LLM_MODEL aus .env (OpenRouter-Format reicht)")
    ap.add_argument("--nur", type=int, nargs="+", help="nur diese Fragennummern")
    ap.add_argument("--nur-pruefen", action="store_true")
    ap.add_argument("--timeout", type=int, default=900, help="Sekunden je Frage")
    a = ap.parse_args()
    EV_DIR.mkdir(exist_ok=True)
    if not a.nur_pruefen:
        if not opencode_bin():
            print("OpenCode nicht gefunden (PATH oder ~/.opencode/bin).")
            return 1
        backup = session.load()
        try:
            bundles = choose_bundles(BIDDER, (REPO / DEFAULT_RFP).read_text(encoding="utf-8"))
            # Frage 5 prüft, ob der Agent ein fehlendes Bundle vorschlägt -> dieses Bundle bleibt getrennt
            bundles = [b for b in bundles if b not in {q.get("expect_bundle") for q in QUESTIONS}]
            session.start(BIDDER)
            session.set_selected(bundles)
            session.set_input(Path(DEFAULT_RFP).name, (REPO / DEFAULT_RFP).read_text(encoding="utf-8"))
            print(f"Delphine, verbunden: {', '.join(bundles)}")
            for q in QUESTIONS:
                if not a.nur or q["nr"] in a.nur:
                    run_question(q, a.model, a.timeout)
        finally:
            if backup.get("persona"):
                session.save(backup)
    (EV_DIR / "README.md").write_text(check(), encoding="utf-8")
    print(f"\nPrüfbericht: {EV_DIR / 'README.md'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
