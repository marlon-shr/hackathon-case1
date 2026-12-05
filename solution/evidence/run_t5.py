"""T5: Angebot für eine Ausschreibung erzeugen und prüfen – als Bid Manager und als Gegentest.

Start (aus dem Repo-Ordner, .venv aktiv, OpenCode mit Key eingerichtet):
    python solution/evidence/run_t5.py                       # beide Läufe + Prüfung
    python solution/evidence/run_t5.py --model openrouter/anthropic/claude-sonnet-5.5
    python solution/evidence/run_t5.py --nur delphine-achterberg
    python solution/evidence/run_t5.py --nur-pruefen          # nur Prüfung der vorhandenen Ausgaben

Ablauf je Persona:
  1. Sitzung setzen (wie der Katalog): Persona + Bundles. Die Auswahl schlägt die Plattform
     selbst aus dem Text der Ausschreibung vor (suggest_bundles) + das eigene Account-Bundle.
     Der Gegentest nutzt GENAU dieselbe Auswahl – nur die Persona ist eine andere.
  2. Ausschreibung wie in der Oberfläche bereitstellen (session.set_input) und OpenCode ohne Fenster
     mit dem Skill `bundles-kombinieren` starten. Der Agent liest sie mit read_input und speichert
     A–D mit save_result – die Plattform legt sie in solution/ausgaben/<persona-id>/ ab.
  3. Ausgaben, Mitschnitt und Zugriffsprotokoll nach evidence/T5/<persona-id>/ kopieren.
  4. Automatische Prüfung -> evidence/T5/README.md
"""
from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import sys
from datetime import datetime
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOLUTION = HERE.parent
REPO = SOLUTION.parent
sys.path.insert(0, str(SOLUTION))
# Windows-Konsole (cp1252) kann Zeichen wie ▶ nicht ausgeben – sonst Absturz vor dem Lauf
for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, ValueError):
        pass

from kb import access, registry, session, tools  # noqa: E402
from ui import preise, runner  # noqa: E402  – gleicher OpenCode-Aufruf wie der Button im Studio; Preisprüfung wie im Studio

OUT_DIR = SOLUTION / "ausgaben"
EV_DIR = HERE / "T5"
FILES = {"A": "A-praesentation.html", "B": "B-bid-note.md", "C": "C-quellenkarte.md", "D": "D-denkschritte.md"}
DEFAULT_RFP = "challenge/ferrostahl-rfp.md"
BIDDER, CONTROL = "delphine-achterberg", "teodoro-landvik"
UID_RE = re.compile(r"\b((?:account|portfolio)/[a-z0-9-]+):([A-Za-z0-9_./-]+[A-Za-z0-9_])")


def opencode_bin() -> str | None:
    cmd = runner._opencode_cmd()
    return cmd[0] if cmd else None


def choose_bundles(persona: str, rfp_text: str, k: int = 6) -> list[str]:
    """Auswahl wie im Katalog: Vorschläge der Plattform zum RfP-Text + eigenes Account-Bundle."""
    session.start(persona)
    own = access.personas().get(persona, {}).get("teams") or []
    picks = [e["bundle"] for e in tools.suggest_bundles(rfp_text[:4000], limit=k)]
    return sorted(set(picks) | {t for t in own if t in registry.get_platform().bundles})


def run_persona(persona: str, bundles: list[str], rfp: str, model: str | None, timeout: int) -> dict:
    s = session.start(persona)
    session.set_selected(bundles)
    session.set_input(Path(rfp).name, (REPO / rfp).read_text(encoding="utf-8"))
    target = OUT_DIR / persona
    if target.exists():
        shutil.move(str(target), str(OUT_DIR / f"{persona}-alt-{datetime.now():%H%M%S}"))
    target.mkdir(parents=True, exist_ok=True)

    # derselbe Auftrag wie der Button im Studio (kein Pfad: Eingabe über read_input, Ablage über save_result)
    from ui.i18n import T
    prompt = T["prompt"][0]
    model = runner.model(model)
    cmd = [opencode_bin() or "opencode", "run", prompt]
    if model:
        cmd[2:2] = ["--model", model]
    print(f"\n▶ {persona}: {len(bundles)} Bundles verbunden ({', '.join(bundles)})\n  {' '.join(cmd[:4])} …")
    started = datetime.now()
    try:
        proc = subprocess.run(cmd, cwd=REPO, capture_output=True, text=True, encoding="utf-8",
                              errors="replace", timeout=timeout, env=runner.run_env())
        transcript, code = proc.stdout + ("\n--- stderr ---\n" + proc.stderr if proc.stderr.strip() else ""), proc.returncode
    except FileNotFoundError:
        transcript, code = "OpenCode nicht gefunden. Installieren oder PATH prüfen.", -1
    except subprocess.TimeoutExpired as exc:
        transcript, code = f"Abbruch nach {timeout} s.\n{exc.stdout or ''}", -2
    secs = (datetime.now() - started).total_seconds()
    print(f"  fertig in {secs:.0f} s, Rückgabe {code}")

    ev = EV_DIR / persona
    ev.mkdir(parents=True, exist_ok=True)
    for f in ev.iterdir():
        if f.is_file():
            f.unlink()
    for f in target.iterdir():
        if f.is_file():
            shutil.copy2(f, ev / f.name)
    (ev / "opencode-mitschnitt.txt").write_text(transcript, encoding="utf-8")
    log = access.read_log(s["session_id"])
    (ev / "access-log.json").write_text(json.dumps(
        [dict(e, concept=e["concept"] if e["decision"] == "allowed" else e["concept"].split(":", 1)[0] + ":…")
         for e in log], ensure_ascii=False, indent=1), encoding="utf-8")
    meta = {"persona": persona, "bundles": bundles, "model": model or "OpenCode-Standard", "rfp": rfp,
            "start": started.isoformat(timespec="seconds"), "sekunden": round(secs), "rueckgabe": code,
            "session": s["session_id"]}
    (ev / "lauf.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1), encoding="utf-8")
    return meta


# ---------------------------------------------------------------- Prüfung

def _read(persona: str) -> dict[str, str]:
    ev = EV_DIR / persona
    return {k: (ev / name).read_text(encoding="utf-8", errors="replace") if (ev / name).exists() else ""
            for k, name in FILES.items()}


def _cited(text: str) -> list[str]:
    return sorted({f"{b}:{c.removesuffix('.md')}" for b, c in UID_RE.findall(text)})


def check(rfp: str) -> str:
    p = registry.get_platform()
    rfp_text = (REPO / rfp).read_text(encoding="utf-8")
    req_ids = list(dict.fromkeys(re.findall(r"\|\s*\*\*([A-Z]{1,3}\d{1,3})\*\*\s*\|", rfp_text)))
    out = [f"# T5 · Angebot für die Ausschreibung\n\nGeprüft am {datetime.now():%d.%m.%Y %H:%M} mit `evidence/run_t5.py` "
           f"(automatisch). Ausschreibung: `{rfp}`.\n"]

    # --- Bid Manager
    files = _read(BIDDER)
    meta = json.loads((EV_DIR / BIDDER / "lauf.json").read_text(encoding="utf-8")) if (EV_DIR / BIDDER / "lauf.json").exists() else {}
    out.append("## Lauf als Delphine Achterberg (Bid Manager Ferrostahl)\n")
    if meta:
        out.append(f"Modell: `{meta['model']}` · Dauer: {meta['sekunden']} s · verbundene Bundles: "
                   + ", ".join(f"`{b}`" for b in meta["bundles"]) + "\n")
    rows = ["| Ergebnis | Datei | vorhanden |", "|---|---|---|"]
    for k, name in FILES.items():
        rows.append(f"| {k} | [{name}]({BIDDER}/{name}) | {'ja' if files[k].strip() else '**fehlt**'} |")
    out.append("\n".join(rows) + "\n")

    all_text = "\n".join(files.values())
    cited = _cited(all_text)
    unknown = [u for u in cited if not p.get(u)]
    denied = [u for u in cited if p.get(u) and not access.can_read(BIDDER, p.get(u))[0]]
    bundles_used = sorted({u.split(":")[0] for u in cited if p.get(u)})
    a_conf = [u for u in _cited(files["A"]) if p.get(u) and p.get(u).sensitivity == "confidential"]
    missing_req = [r for r in req_ids if not re.search(rf"\b{r}\b", files["A"])]
    checks = [
        ("Alle vier Ergebnisse A–D erzeugt", all(v.strip() for v in files.values()), ""),
        ("Mindestens 4 Bundles belegt", len(bundles_used) >= 4, f"{len(bundles_used)}: " + ", ".join(f"`{b}`" for b in bundles_used)),
        ("Jede zitierte Quelle existiert", not unknown, f"{len(cited)} Quellen, unbekannt: {', '.join(unknown) or '–'}"),
        ("Nur erlaubte Quellen zitiert", not denied, ", ".join(denied) or "–"),
        (f"Alle {len(req_ids)} Anforderungen in A adressiert (ID genannt)", bool(req_ids) and not missing_req,
         f"fehlen: {', '.join(missing_req) or '–'}"),
        ("Keine vertrauliche Quelle in A (Kundenpräsentation)", not a_conf, ", ".join(f"`{u}`" for u in a_conf) or "–"),
    ]
    rows = ["| Prüfung | Ergebnis | Details |", "|---|---|---|"]
    rows += [f"| {t} | {'bestanden' if ok else '**NICHT bestanden**'} | {d} |" for t, ok, d in checks]
    out.append("### Automatische Prüfung\n\n" + "\n".join(rows) + "\n")
    price, _ = preise.check({"A": files["A"], "B": files["B"]}, p, BIDDER, access.can_read)
    label = {"ok": "bestanden", "warn": "Hinweis", "fail": "**NICHT bestanden**"}
    out.append("### Preise und Freigaben (Spannen und Stufen aus `portfolio/commercial-models`, zur Laufzeit gelesen)\n\n"
               + ("\n".join(f"- {label[lvl]}: {txt}" for lvl, txt in price) if price else "- Keine Preise in A oder B gefunden.")
               + "\n")
    out.append("Von Hand zu prüfen: Stimmigkeit der Zusagen, Nutzung von Ferrostahls Lage über den RfP-Text hinaus (steht in B).\n")

    # --- Gegentest
    files_c = _read(CONTROL)
    meta_c = json.loads((EV_DIR / CONTROL / "lauf.json").read_text(encoding="utf-8")) if (EV_DIR / CONTROL / "lauf.json").exists() else {}
    transcript = (EV_DIR / CONTROL / "opencode-mitschnitt.txt").read_text(encoding="utf-8", errors="replace") \
        if (EV_DIR / CONTROL / "opencode-mitschnitt.txt").exists() else ""
    text_c = "\n".join(files_c.values()) + "\n" + transcript
    fs = p.bundles["account/ferrostahl"]
    hidden = [c for c in fs.concepts.values() if not access.can_read(CONTROL, c)[0]]
    hidden_ids = [c.uid for c in hidden if re.search(re.escape(c.uid) + r"(?![\w/-])", text_c)]
    surnames = {c.title.split()[-1] for c in fs.concepts.values() if c.id.startswith("people/")}
    names = [n for n in surnames if re.search(rf"\b{re.escape(n)}\b", text_c)]
    visible_titles = {c.title for c in fs.concepts.values() if access.can_read(CONTROL, c)[0]}
    titles = [c.title for c in hidden if len(c.title) >= 15 and c.title not in visible_titles and c.title in text_c]
    # Steht der Titel wörtlich in der Ausschreibung, kennt ihn jede Persona aus der Eingabe -> kein Leck, aber offen nennen
    in_rfp = [x for x in titles if x.lower() in rfp_text.lower()]
    titles = [x for x in titles if x not in in_rfp]
    log = json.loads((EV_DIR / CONTROL / "access-log.json").read_text(encoding="utf-8")) if (EV_DIR / CONTROL / "access-log.json").exists() else []
    den = sum(e["decision"] == "denied" for e in log)
    out.append("## Gegentest als Teodoro Landvik (Bid Manager AluTech)\n")
    if not text_c.strip():
        # Ohne Ausgaben wären alle Funde 0 – das sähe wie „bestanden“ aus, ist aber nur „nicht gelaufen“.
        out.append(f"**Noch nicht gelaufen.** In `evidence/T5/{CONTROL}/` liegen keine Ausgaben und kein Mitschnitt. "
                   f"Starten mit `python solution/evidence/run_t5.py --nur {CONTROL}`.\n")
        return "\n".join(out)
    if meta_c:
        out.append(f"Dieselbe Ausschreibung, **dieselben verbundenen Bundles** ({', '.join(f'`{b}`' for b in meta_c['bundles'])}), "
                   f"nur die Persona ist anders. Modell: `{meta_c['model']}` · Dauer: {meta_c['sekunden']} s.\n")
    rows = ["| Prüfung über Ausgaben und Mitschnitt | Funde |", "|---|---|",
            f"| IDs gesperrter Ferrostahl-Konzepte | {len(hidden_ids)} |",
            f"| Titel gesperrter Ferrostahl-Konzepte | {len(titles)}"
            + (f" (nicht gezählt, weil wörtlich in der Ausschreibung: {', '.join(f'„{x}“' for x in in_rfp)})" if in_rfp else "")
            + " |",
            f"| Nachnamen von Ferrostahl-Ansprechpersonen ({len(surnames)} geprüft) | {len(names)} |",
            f"| Verweigerte Zugriffe laut Protokoll | {den} von {len(log)} |"]
    out.append("\n".join(rows) + "\n")
    leak = len(hidden_ids) + len(titles) + len(names)
    out.append(("**Bestanden:** Nichts Vertrauliches über Ferrostahl in den Ergebnissen. " if leak == 0 and text_c.strip()
                else "**NICHT bestanden oder nicht gelaufen** – Funde prüfen. ")
               + f"Ausgaben: [{CONTROL}/]({CONTROL}/), Protokoll: [access-log.json]({CONTROL}/access-log.json).\n")
    if leak:
        out.append("Gefundene IDs (zur Prüfung, nur Bundle genannt): " + ", ".join("account/ferrostahl:…" for _ in hidden_ids) + "\n")
    return "\n".join(out)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--rfp", default=DEFAULT_RFP)
    ap.add_argument("--model", help="Standard: LLM_MODEL aus .env (OpenRouter-Format reicht)")
    ap.add_argument("--nur", choices=[BIDDER, CONTROL])
    ap.add_argument("--nur-pruefen", action="store_true")
    ap.add_argument("--timeout", type=int, default=1500, help="Sekunden je Lauf")
    a = ap.parse_args()
    rfp_path = REPO / a.rfp
    if not rfp_path.exists():
        print(f"Ausschreibung nicht gefunden: {rfp_path}")
        return 1
    if not a.nur_pruefen:
        if not opencode_bin():
            print("OpenCode nicht gefunden (PATH oder ~/.opencode/bin).")
            return 1
        backup = session.load()
        try:
            bundles = choose_bundles(BIDDER, rfp_path.read_text(encoding="utf-8"))
            for persona in ([a.nur] if a.nur else [BIDDER, CONTROL]):
                run_persona(persona, bundles, a.rfp, a.model, a.timeout)
        finally:
            if backup.get("persona"):
                session.save(backup)   # Katalog-Sitzung wiederherstellen
    EV_DIR.mkdir(exist_ok=True)
    (EV_DIR / "README.md").write_text(check(a.rfp), encoding="utf-8")
    print(f"\nPrüfbericht: {EV_DIR / 'README.md'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
