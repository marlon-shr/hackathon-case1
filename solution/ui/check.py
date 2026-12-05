"""Prüfung der Agenten-Ergebnisse A–D ohne KI (kein Guthaben, deterministisch).

Gleicht die Quellenkarte (C) mit den echten Bundles ab und prüft die Präsentation (A):
- Gibt es jedes zitierte Konzept wirklich? (sonst: erfundene Quelle)
- Darf die aktive Persona es sehen? (sonst: Zugriffsproblem)
- Stammt etwas in A aus einem confidential-Konzept? (echte sensitivity aus den Metadaten,
  nicht die Angabe des Agenten)
- Hat jeder Verweis [n] in A eine Zeile in C?
- Lädt A externe Dateien oder Skripte?
Fallen werden gemeldet, nicht still korrigiert.
"""
from __future__ import annotations

import re
from pathlib import Path

from . import preise

UID_RE = re.compile(r"\b([a-z0-9-]+/[a-z0-9-]+):([A-Za-z0-9_./-]+[A-Za-z0-9_-])")
REF_RE = re.compile(r"\[(\d{1,3})\]")
ROW_NR_RE = re.compile(r"^\|\s*\[?(\d{1,3})\]?\s*\|")
EXTERNAL_RE = re.compile(r"<(script|link|img|iframe)\b[^>]*\b(src|href)\s*=\s*[\"']?(https?:)?//", re.I)
MONEY_RE = re.compile(r"(\d[\d.,]*\s?(€|EUR|Mio\.?|k€))|(€\s?\d)", re.I)

FILES = {"A": "A-praesentation.html", "B": "B-bid-note.md", "C": "C-quellenkarte.md", "D": "D-denkschritte.md"}


def _rows(c_text: str) -> list[dict]:
    """Zeilen der Quellenkarte: Nummer, Zeilentext, zitierte Konzepte, Verwendung in A?"""
    rows = []
    for line in c_text.splitlines():
        m = ROW_NR_RE.match(line.strip())
        if not m:
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        used = cells[-1] if cells else ""
        rows.append({"nr": int(m.group(1)), "line": line, "uids": UID_RE.findall(line),
                     "in_a": bool(re.search(r"\bA\b", used))})
    return rows


def run(out_dir: Path, platform, persona: str | None, can_read) -> dict:
    """Ergebnis: {files: {A: bool…}, findings: [(stufe, text)], stats: {…}}.
    stufe: "ok" | "warn" | "fail". can_read(persona, concept) -> (bool, grund)."""
    have = {k: (out_dir / f).exists() for k, f in FILES.items()}
    findings: list[tuple[str, str]] = []
    stats: dict = {}

    def read(key: str) -> str:
        try:
            return (out_dir / FILES[key]).read_text(encoding="utf-8", errors="replace")
        except OSError:
            return ""

    missing = [k for k, ok in have.items() if not ok]
    if missing:
        findings.append(("warn", f"Es fehlen: {', '.join(missing)}."))
    if not have["C"]:
        findings.append(("warn", "Ohne Quellenkarte (C) lassen sich Belege nicht prüfen."))
        return {"files": have, "findings": findings, "stats": stats}

    rows = _rows(read("C"))
    all_uids = {f"{b}:{p}" for r in rows for b, p in r["uids"]}
    stats["Aussagen in C"] = len(rows)
    stats["zitierte Konzepte"] = len(all_uids)
    stats["Bundles"] = len({u.split(":", 1)[0] for u in all_uids})

    # "gibt es nicht" und "nicht freigegeben" bewusst gleich melden: sonst verrät die Prüfung,
    # ob ein gesperrtes Konzept existiert.
    unknown, conf_in_a = [], []
    for r in rows:
        for b, p in r["uids"]:
            uid = f"{b}:{p.removesuffix('.md')}"
            c = platform.get(uid)
            if not c or not can_read(persona, c)[0]:
                unknown.append(f"[{r['nr']}]")
                continue
            if r["in_a"] and c.sensitivity == "confidential":
                conf_in_a.append(f"[{r['nr']}]")

    if unknown:
        findings.append(("fail", f"{len(unknown)} Belege sind nicht vorhanden oder für diese Persona nicht "
                                 f"freigegeben (erfunden oder falsch geschrieben?): {', '.join(sorted(set(unknown))[:8])}"))
    else:
        findings.append(("ok", "Alle zitierten Konzepte gibt es wirklich und sind freigegeben."))
    if conf_in_a:
        findings.append(("fail", f"In der Kundenpräsentation stehen Aussagen aus vertraulichen Konzepten: "
                                 f"{', '.join(sorted(set(conf_in_a))[:8])}"))
    elif rows:
        findings.append(("ok", "Nichts aus vertraulichen Konzepten in der Kundenpräsentation."))
    if stats["Bundles"] < 4:
        findings.append(("warn", f"Nur {stats['Bundles']} Bundles belegt, gefordert sind mindestens 4."))
    else:
        findings.append(("ok", f"Belege aus {stats['Bundles']} Bundles."))

    if have["A"]:
        a = read("A")
        refs = {int(n) for n in REF_RE.findall(re.sub(r"<[^>]+>", " ", a))}
        known = {r["nr"] for r in rows}
        dangling = sorted(refs - known)
        stats["Verweise in A"] = len(refs)
        if "{{" in a:
            findings.append(("fail", "In der Präsentation stehen noch Platzhalter {{…}} aus der Vorlage."))
        if dangling:
            findings.append(("fail", f"Verweise in A ohne Zeile in C: {', '.join(f'[{n}]' for n in dangling[:8])}"))
        elif refs:
            findings.append(("ok", f"Alle {len(refs)} Verweise in A haben einen Beleg in C."))
        else:
            findings.append(("warn", "Die Präsentation enthält keine Verweise [n] auf Belege."))
        reqs = len(re.findall(r'class="pill (ok|part|dev)"', a))
        stats["Anforderungen mit Position"] = reqs
        if not reqs:
            findings.append(("warn", "Keine Anforderungstabelle mit Positionen gefunden."))
        if EXTERNAL_RE.search(a):
            findings.append(("fail", "Die Präsentation lädt externe Dateien oder Skripte."))
        if MONEY_RE.search(re.sub(r"<[^>]+>", " ", a)):
            findings.append(("warn", "A nennt Beträge: Herleitung aus den Spannen in B prüfen."))
    # Preise gegen die dokumentierten Spannen und Freigabestufen (ui/preise.py, Werte aus den Bundles)
    price_findings, price_stats = preise.check({"A": read("A"), "B": read("B")}, platform, persona, can_read)
    findings += price_findings
    stats.update(price_stats)
    if have["B"] and "intern" not in read("B")[:300].lower():
        findings.append(("warn", "Die Bid Note ist oben nicht als intern gekennzeichnet."))
    return {"files": have, "findings": findings, "stats": stats}
