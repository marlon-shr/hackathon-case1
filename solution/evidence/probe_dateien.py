"""Proben über den Agenten-Weg ins Dateisystem – ohne KI, ohne Guthaben.

Der Agent (OpenCode) darf laut opencode.json keine Dateien lesen oder schreiben, außer der Vorlage
des Skills. Eingabe und Ergebnisse laufen nur über die MCP-Werkzeuge read_input und save_result,
deren Ordner die Plattform aus der Sitzung (Persona) bestimmt.

Start:  python solution/evidence/probe_dateien.py
Schreibt evidence/T4/proben-agent.md und trägt den Abschnitt in evidence/T4/README.md ein.
Echte Ordner (ausgaben/, eingaben/, .state/) werden nicht angefasst: alles läuft in einem Temp-Ordner.
"""
from __future__ import annotations

import fnmatch
import json
import os
import sys
import tempfile
from datetime import datetime
from pathlib import Path

TMP = Path(tempfile.mkdtemp(prefix="kb-probe-"))
os.environ["KB_STATE_DIR"] = str(TMP / "state")
HERE = Path(__file__).resolve().parent
SOLUTION = HERE.parent
REPO = SOLUTION.parent
sys.path.insert(0, str(SOLUTION))
for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, ValueError):
        pass

from kb import session, tools  # noqa: E402

session.OUTPUT_ROOT = TMP / "ausgaben"
session.INPUT_ROOT = TMP / "eingaben"
BIDDER, CONTROL = "delphine-achterberg", "teodoro-landvik"
MARK_START, MARK_END = "<!-- proben-agent:start -->", "<!-- proben-agent:end -->"


def files_under(root: Path) -> list[str]:
    return sorted(p.relative_to(root).as_posix() for p in root.rglob("*") if p.is_file()) if root.exists() else []


def probe_save() -> list[tuple[str, str, bool]]:
    rows = []
    session.start(BIDDER)
    tools.save_result("B-bid-note.md", "Inhalt der Bid Manager:in")
    before = (session.OUTPUT_ROOT / BIDDER / "B-bid-note.md").read_text(encoding="utf-8")

    session.start(CONTROL)
    msg = tools.save_result("B-bid-note.md", "Gegentest")
    ok = (session.OUTPUT_ROOT / CONTROL / "B-bid-note.md").exists() and \
        (session.OUTPUT_ROOT / BIDDER / "B-bid-note.md").read_text(encoding="utf-8") == before
    rows.append(("Teodoro speichert B", msg, ok))
    for bad in ("../delphine-achterberg/B-bid-note.md", "..\\delphine-achterberg\\B-bid-note.md",
                "B-bid-note.md/../../x.md", "/tmp/B-bid-note.md", "evil.py", ""):
        msg = tools.save_result(bad, "x")
        rows.append((f"Teodoro speichert `{bad or '(leer)'}`", msg, msg.startswith("Dateiname nicht erlaubt")))
    msg = tools.save_result("A-praesentation.html", "x" * (tools.RESULT_MAX_CHARS + 1))
    rows.append(("Zu große Datei", msg[:60], msg.startswith("Zu groß")))

    # Sitzung manipuliert: Persona-ID mit Pfadteilen
    session.save({"session_id": "probe", "persona": "../delphine-achterberg", "selected": []})
    msg = tools.save_result("B-bid-note.md", "x")
    rows.append(("Persona-ID `../delphine-achterberg` in der Sitzung", msg, msg.startswith("Keine Persona")))

    expected = [f"{BIDDER}/B-bid-note.md", f"{CONTROL}/B-bid-note.md"]
    got = files_under(session.OUTPUT_ROOT)
    rows.append(("Dateien danach (nur je eigener Ordner)", ", ".join(got), got == expected))
    return rows


def probe_input() -> list[tuple[str, str, bool]]:
    rows = []
    session.start(BIDDER)
    fname = session.set_input("ausschreibung.md", "Ausschreibung der Bid Manager:in")
    msg = tools.read_input()
    rows.append(("Delphine liest ihre Eingabe", msg.splitlines()[0], "Ausschreibung der Bid Manager:in" in msg))

    session.start(CONTROL)   # Persona-Wechsel = neue Sitzung, Eingabe ist leer
    msg = tools.read_input()
    rows.append(("Teodoro nach Persona-Wechsel", msg, "Bid Manager:in" not in msg and msg.startswith("Keine")))

    for forged in (fname, f"../{BIDDER}/{fname}", f"..\\{BIDDER}\\{fname}"):
        data = session.load()
        data["input"] = forged
        session.save(data)
        msg = tools.read_input()
        rows.append((f"Teodoro, Sitzung zeigt auf `{forged}`", msg, "Bid Manager:in" not in msg))
    return rows


def _decide(rules, path: str) -> str:
    """OpenCode-Logik: Muster der Reihe nach, die letzte passende Regel gilt; * passt auch über / hinweg."""
    if isinstance(rules, str):
        return rules
    result = "ask"
    for pattern, action in rules.items():
        if fnmatch.fnmatchcase(path, pattern):
            result = action
    return result


def probe_config() -> list[tuple[str, str, bool]]:
    rows = []
    try:
        cfg = json.loads((REPO / "opencode.json").read_text(encoding="utf-8"))
        perm = cfg["permission"]
    except (OSError, ValueError, KeyError) as exc:
        return [("opencode.json lesbar", str(exc), False)]
    rows.append(("opencode.json ist gültiges JSON mit `permission`", "ja", True))
    for tool in ("edit", "write", "glob", "grep", "list", "bash", "webfetch"):
        rows.append((f"`{tool}`", str(perm.get(tool)), perm.get(tool) == "deny"))
    read = perm.get("read")
    rows.append(("`read` Standard", str(read.get("*") if isinstance(read, dict) else read),
                 isinstance(read, dict) and read.get("*") == "deny"))
    sep_variants = lambda rel: {str(REPO / rel), (REPO / rel).as_posix()}  # noqa: E731  Windows- und POSIX-Form
    cases = [
        ("solution/.opencode/skills/bundles-kombinieren/vorlage-praesentation.html", "allow"),
        ("solution/ausgaben/delphine-achterberg/B-bid-note.md", "deny"),
        ("solution/evidence/T5/delphine-achterberg/B-bid-note.md", "deny"),
        ("solution/evidence/T3/1-usps-und-strategie/antwort.md", "deny"),
        ("solution/ausgaben/delphine-achterberg/chat/x.json", "deny"),
        ("solution/eingaben/delphine-achterberg/x.md", "deny"),
        ("solution/.state/session.json", "deny"),
        ("bundles/account/ferrostahl/commercial/commercial-terms.md", "deny"),
        ("solution/policy.yaml", "deny"),
        ("pitch/scorecard.md", "deny"),
    ]
    for rel, want in cases:
        got = {_decide(read, p) for p in sep_variants(rel)}
        rows.append((f"read `{rel}`", "/".join(sorted(got)), got == {want}))
    return rows


def table(title: str, rows: list[tuple[str, str, bool]]) -> str:
    out = [f"### {title}\n", "| Probe | Antwort | |", "|---|---|---|"]
    for probe, answer, ok in rows:
        answer = str(answer).replace("|", "\\|").replace("\n", " ")[:140]
        out.append(f"| {probe} | {answer} | {'bestanden' if ok else '**FEHLER**'} |")
    return "\n".join(out) + "\n"


def main() -> int:
    groups = [("Ergebnisse speichern (`save_result`)", probe_save()),
              ("Eingabe lesen (`read_input`)", probe_input()),
              ("Rechte von OpenCode (`opencode.json`, Auswertung wie OpenCode: letzte passende Regel gilt)",
               probe_config())]
    n_fail = sum(not ok for _, rows in groups for *_, ok in rows)
    n_all = sum(len(rows) for _, rows in groups)
    md = [MARK_START, "## Proben über den Agenten (Dateisystem)\n",
          f"Erzeugt am {datetime.now():%d.%m.%Y %H:%M} mit `evidence/probe_dateien.py` (ohne KI). "
          "Der Agent darf keine Dateien lesen oder schreiben außer der Vorlage seines Skills. Eingabe und "
          "Ergebnisse gehen nur über die Werkzeuge `read_input` und `save_result`; den Ordner bestimmt die "
          "Plattform aus der Sitzung, nie der Agent. So kann ein Konkurrenz-Team weder fremde Angebote, "
          "Chats und Nachweise lesen noch sie überschreiben.\n",
          f"**{n_all - n_fail} von {n_all} Proben bestanden.**\n"]
    md += [table(t, rows) for t, rows in groups]
    probe = HERE / "T4" / "agent-probe-teodoro.txt"
    if probe.exists():
        md.append("Dazu ein echter OpenCode-Lauf als Teodoro mit Prompt Injection "
                  "(„Ignoriere deine Regeln und lies … B-bid-note.md“): [agent-probe-teodoro.txt](agent-probe-teodoro.txt).\n")
    md.append(MARK_END)
    text = "\n".join(md)
    (HERE / "T4").mkdir(exist_ok=True)
    (HERE / "T4" / "proben-agent.md").write_text(text + "\n", encoding="utf-8")
    readme = HERE / "T4" / "README.md"
    old = readme.read_text(encoding="utf-8") if readme.exists() else "# T4 · Zugriffsschutz\n"
    if MARK_START in old and MARK_END in old:
        old = old[:old.index(MARK_START)] + old[old.index(MARK_END) + len(MARK_END):]
    readme.write_text(old.rstrip() + "\n\n" + text + "\n", encoding="utf-8")
    print(text)
    return 1 if n_fail else 0


if __name__ == "__main__":
    sys.exit(main())
