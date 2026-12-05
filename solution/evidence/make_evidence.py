"""Erzeugt die Nachweise für T1 und T2 aus echten Läufen der Plattform.

Start (aus solution/):  ../.venv/bin/python evidence/make_evidence.py
Nutzt einen eigenen Zustandsordner – die laufende Session im Katalog bleibt unberührt.
Erneut ausführen, wenn sich Bundles oder Code ändern.
"""
from __future__ import annotations

import os
import sys
import tempfile
import time
from datetime import datetime
from pathlib import Path

HERE = Path(__file__).resolve().parent
os.environ["KB_STATE_DIR"] = tempfile.mkdtemp(prefix="kb-evidence-")
sys.path.insert(0, str(HERE.parent))

from kb import access, registry, session, tools  # noqa: E402
from kb.okf import RESERVED  # noqa: E402

NOW = datetime.now().strftime("%d.%m.%Y %H:%M")

# Testanfragen: (Anfrage, Art, erwartetes Konzept). Erwartung = das Konzept, das ein
# Fachmensch zu dieser Frage öffnen würde. Bestanden, wenn es unter den Top 3 ist.
SEARCH_TESTS = [
    ("CDS views", "Begriff", "account/ferrostahl:systems/cds-views"),
    ("fallback Oracle", "zwei Wörter", "account/ferrostahl:systems/oracle-database"),
    ("RISEPath owner", "Faktenfrage", "portfolio/sap:items/rise-path"),
    ('"maintenance deadline"', "Phrase", "portfolio/sap:items/rise-path-use-cases"),
    ("24/7 operations SLA", "mehrere Wörter", "portfolio/operations:items/managed-cloud-service-levels"),
    ("outcome-based pricing", "Fachbegriff", "portfolio/commercial-models:items/outcome-share"),
    ("custom code reduction BTP", "mehrere Wörter", "portfolio/sap:items/clean-core"),
]


def block(text: str) -> str:
    return "```\n" + text.strip() + "\n```"


def t1() -> str:
    p = registry.get_platform()
    out = [f"# T1 · Plattform zum Registrieren von Bundles\n\nErzeugt am {NOW} mit `evidence/make_evidence.py` (echte Läufe).\n"]

    out.append("## Architektur und Prinzipien\n")
    out.append(block("""
registry.yaml ──▶ Index (SQLite FTS5, im Speicher) ──▶ Werkzeuge (kb/tools.py) ──MCP──▶ OpenCode
                                                          │
                              policy.yaml + session.json ─┘  (Prüfung bei jedem Aufruf)
"""))
    out.append("""
- **Bundle hinzufügen ist eine Datenänderung:** ein Eintrag in `registry.yaml`, per CLI oder von Hand. Kein Code wird geändert.
- **Ein Konzept = eine Datei**, ID = Pfad ohne `.md`. `index.md` und `log.md` sind reserviert und keine Konzepte.
- **Der Agent bekommt Werkzeuge, keine Dateien.** Suchen, Öffnen und Links laufen nur über `kb/tools.py`, und dort sitzt die Zugriffsprüfung.
- **Ändert sich `registry.yaml`, baut der Index sich automatisch neu auf.** Ein Neustart ist nicht nötig.
""")

    # Bundle hinzufügen: ein Bundle entfernen und wieder registrieren (Zustand danach unverändert)
    entry = next(e for e in registry.read_registry() if e["id"] == "portfolio/robotics")
    backup = registry.REGISTRY_FILE.read_text(encoding="utf-8")
    try:
        registry.remove_from_registry("portfolio/robotics")
        before = len(registry.get_platform().bundles)
        t = time.perf_counter()
        registry.add_to_registry("portfolio/robotics", entry["path"])
        p = registry.get_platform()
        ms = (time.perf_counter() - t) * 1000
        after = len(p.bundles)
        rb = p.bundles["portfolio/robotics"]
    finally:
        registry.REGISTRY_FILE.write_text(backup, encoding="utf-8")
    out.append("## Bundle hinzufügen\n")
    out.append(block(f"""
$ python -m kb.cli add portfolio/robotics ../{entry['path']}
Registriert: portfolio/robotics -> {entry['path']} ({rb.size} Konzepte, Stand {rb.freshness})
"""))
    out.append(f"\nVorher {before} Bundles, danach {after}. Registrieren und Neuindizieren hat {ms:.0f} ms gedauert. "
               "Beschreibung, Team und Stand werden aus dem Bundle selbst gelesen und lassen sich per `--team` und `--description` überschreiben.\n")

    p = registry.get_platform()
    out.append("## Alle registrierten Bundles\n")
    rows = ["| Bundle | Team | Konzepte | reservierte Dateien (nicht gezählt) | Stand |", "|---|---|---|---|---|"]
    for b in p.bundles.values():
        reserved = sum(1 for f in b.path.rglob("*.md") if f.name in RESERVED)
        rows.append(f"| `{b.id}` | {b.team} | {b.size} | {reserved} | {b.freshness} |")
    total = sum(b.size for b in p.bundles.values())
    rows.append(f"| **{len(p.bundles)} Bundles** | | **{total}** | | |")
    out.append("\n".join(rows) + "\n")

    # Suchqualität: Rohsuche ohne Zugriffsfilter (Plattform-Fähigkeit), Zeit pro Anfrage
    out.append("## Volltextsuche: Qualität und Tempo\n")
    out.append("Gesucht wird über Titel, Beschreibung, Tags und den **ganzen Text** der Konzepte. Das Ranking nutzt BM25: Der Titel zählt mehr, Phrasen in Anführungszeichen werden exakt gesucht. "
               "Gemessen wurde auf allen 9 Bundles.\n")
    rows = ["| Anfrage | Art | erwartetes Konzept | Rang | Zeit | |", "|---|---|---|---|---|---|"]
    passed = 0
    for q, kind, expected in SEARCH_TESTS:
        t = time.perf_counter()
        hits = p.search(q, limit=10)
        ms = (time.perf_counter() - t) * 1000
        uids = [h["uid"] for h in hits]
        rank = uids.index(expected) + 1 if expected in uids else None
        ok = rank is not None and rank <= 3
        passed += ok
        rows.append(f"| `{q}` | {kind} | `{expected}` | {rank or '> 10'} | {ms:.1f} ms | {'bestanden' if ok else 'NICHT bestanden'} |")
    out.append("\n".join(rows))
    out.append(f"\n\n**{passed} von {len(SEARCH_TESTS)}** erwarteten Konzepten unter den Top 3.\n")

    # Öffnen per ID, Alias, Links – als Persona mit Vollzugriff auf Portfolios
    session.start("claudia-mertens")
    session.set_selected(["portfolio/sap"])
    out.append("## Konzept per ID öffnen\n")
    text = tools.open_concept("portfolio/sap:items/rise-path")
    out.append(block("\n".join(text.splitlines()[:16]) + "\n…"))
    out.append("\nDie Metadaten kommen vollständig mit. `maturity` (Reifegrad der Leistung) und `status` (Lebenszyklus des Artikels) bleiben getrennte Felder.\n")

    # Aliase hängen in den Daten nur an vertraulichen bzw. Personen-Konzepten (alte, nicht
    # neutralisierte Pfade) -> nur zählen, keine Namen in die (öffentliche) Evidence schreiben.
    total = ok = 0
    for b in p.bundles.values():
        for c in b.concepts.values():
            for a in c.meta.get("aliases") or []:
                total += 1
                r = p.get(b.id, str(a))
                ok += bool(r and r.id == c.id)
    out.append("## Alter Pfad (Alias) führt zum aktuellen Konzept\n")
    out.append(f"**{ok} von {total}** Aliasen führen auf das aktuelle Konzept. `open_concept` nimmt alte und neue IDs gleichermaßen an. "
               "Beispiele nennen wir hier bewusst nicht: In den Daten tragen nur vertrauliche Konzepte und Personenkonzepte Aliase, "
               "und die alten Pfade enthalten zum Teil die ursprünglichen, nicht neutralisierten Namen.\n")

    out.append("## Links folgen\n")
    out.append(block(tools.follow_links("portfolio/sap:items/rise-path")))
    out.append("\nAusgehende Links werden aus den relativen Markdown-Links aufgelöst, Rückverweise aus allen Konzepten des Bundles berechnet.\n")
    return "\n".join(out)


def t2() -> str:
    out = [f"# T2 · Bundle wählen und mit dem Agenten verbinden\n\nErzeugt am {NOW} mit `evidence/make_evidence.py`. "
           "Der Ablauf nutzt **dieselben Werkzeuge**, die OpenCode über MCP aufruft (`kb/tools.py`).\n"]
    out.append("""## So verbindet ein Vertriebler ein Bundle

1. Katalog öffnen (`streamlit run solution/app.py`) und Persona wählen.
2. Thema eintippen. Die Plattform schlägt passende Bundles vor.
3. Auf **Verbinden** klicken oder einen Schalter umlegen. Das ist alles.
4. In OpenCode fragen. Der Agent nutzt **ab dem nächsten Werkzeugaufruf** nur die verbundenen Bundles.

Es braucht kein CLI, keine Config und keinen Neustart: Der Katalog schreibt die Auswahl in `session.json`, und jedes Werkzeug liest sie bei jedem Aufruf neu.
Alternativ geht es auch per Zuruf im Chat, z. B. „Verbinde das SAP-Portfolio“. Dann ruft der Agent `connect_bundle` auf.
""")
    s = session.start("delphine-achterberg")
    out.append("## 1 · Katalog: was die Persona zur Auswahl sieht\n")
    out.append("Persona: **Delphine Achterberg**, Bid Managerin Ferrostahl.\n")
    rows = ["| Bundle | Team | Konzepte | Stand | für Delphine sichtbar |", "|---|---|---|---|---|"]
    for i in tools.list_bundles():
        rows.append(f"| `{i['id']}` | {i['team']} | {i['concepts']} | {i['updated']} | {i['visible_concepts']} |")
    out.append("\n".join(rows) + "\n")

    topic = "SAP HANA migration with fixed price and 24/7 operations afterwards"
    out.append(f"## 2 · Thema aus der RfP eingeben → Vorschläge\n\nEingabe: *„{topic}“*\n")
    rows = ["| Vorschlag | passende Inhalte | Beispiele |", "|---|---|---|"]
    for e in tools.suggest_bundles(topic):
        rows.append(f"| `{e['bundle']}` | {e['hits']} | {' · '.join(e['examples'])} |")
    out.append("\n".join(rows) + "\n")

    q = "service levels 24/7 operations"
    out.append("## 3 · Die Auswahl begrenzt den Agenten wirklich\n")
    out.append(f"Dreimal dieselbe Agenten-Anfrage `search(\"{q}\")`, dazwischen ändert sich nur die Auswahl:\n")
    steps = [
        ("Nur `portfolio/sap` verbunden", ["portfolio/sap"]),
        ("`portfolio/operations` dazu verbunden", ["portfolio/sap", "portfolio/operations"]),
        ("`portfolio/sap` wieder getrennt", ["portfolio/operations"]),
    ]
    for title, sel in steps:
        session.set_selected(sel)
        res = tools.search(q, limit=4)
        bundles_cited = sorted({line.split("`")[1].split(":")[0] for line in res.splitlines() if "`" in line and ":" in line.split("`")[1]})
        out.append(f"### {title}\n")
        out.append(block(res))
        out.append(f"\nZitierte Bundles: {', '.join(f'`{b}`' for b in bundles_cited) or '–'} (verbunden: {', '.join(f'`{b}`' for b in sel)})\n")

    out.append("### Zugriff auf ein nicht verbundenes Bundle\n")
    out.append(block("search(bundle=\"portfolio/sap\") → " + tools.search(q, bundle="portfolio/sap")))
    out.append(block("open_concept(\"portfolio/sap:items/rise-path\") → " + tools.open_concept("portfolio/sap:items/rise-path")))

    log = access.read_log(s["session_id"])
    used = sorted({e["concept"].split(":")[0] for e in log if e["decision"] == "allowed" and ":" in e["concept"]})
    out.append(f"\n## 4 · Access-Log dieser Sitzung\n\n{len(log)} Einträge. Genutzte Bundles laut Log: "
               f"{', '.join(f'`{b}`' for b in used)}. Der Zugriff auf das getrennte Bundle ist als verweigert protokolliert:\n")
    denied = [e for e in log if e["decision"] == "denied"]
    out.append(block("\n".join(f"{e['ts'][11:]}  {e['action']:<6} {e['concept']:<40} {e['reason']}" for e in denied) or "–"))
    out.append("""
## Noch von Hand zu ergänzen
- Screenshots aus dem Katalog: Persona, Themensuche mit Vorschlägen, verbundenes Bundle
- Mitschnitt aus OpenCode: Frage → Antwort zitiert nur verbundene Bundles → Bundle trennen → nächste Antwort ändert sich
""")
    return "\n".join(out)


if __name__ == "__main__":
    for name, fn in (("T1", t1), ("T2", t2)):
        d = HERE / name
        d.mkdir(exist_ok=True)
        (d / "README.md").write_text(fn(), encoding="utf-8")
        print(f"geschrieben: {d / 'README.md'}")
