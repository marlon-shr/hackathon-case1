# Pitch-Bausteine: Plattform & Zugriff (T1, T2, T4)

Stand 5.12., 14:50 · Code in `solution/` · Nachweise in `solution/evidence/` · Angebot und Skill: siehe `scorecard.md`

## In einem Satz
**OpenBrain** ist eine Plattform, auf der 3C-Teams ihr Wissen als Bundle registrieren und Bid Manager es **mit einem Klick** ihrem KI-Agenten geben. Der Agent sieht dabei **nur, was die Person sehen darf**, auch wenn man ihn austricksen will.

## Architektur (ein Bild)
```
 Bid Manager ──▶ Oberfläche (Streamlit): Persona, Bundles verbinden, Fragen, Angebot
                   │ schreibt Persona + gewählte Bundles
                   ▼
                session.json ◀── bei JEDEM Werkzeugaufruf neu gelesen ──┐
                                                                        │
 Chat / Angebot ──▶ OpenCode-Agent + Skill ──MCP──▶ Bundle-Werkzeuge ───┴─▶ Zugriffsprüfung (policy.yaml)
                                                         │                  + Schwärzung ─▶ Zugriffsprotokoll
                                                         ▼
                                     Suchindex je Persona (nur Sichtbares, geschwärzt)
                                                         ▼
                                           9 Bundles (registry.yaml)
```
**Prinzip:** Der Agent bekommt keine Dateien, nur Werkzeuge. Jedes Werkzeug prüft Auswahl und Rolle, **bevor** etwas herausgeht.

## Was gebaut ist

**T1 – Plattform**
- Bundle hinzufügen = ein Befehl, keine Codeänderung: `python -m kb.cli add <id> <ordner>` → Eintrag in `registry.yaml`
- **9 Bundles, 592 Konzepte** registriert (`index.md`/`log.md` korrekt nicht mitgezählt)
- **Volltextsuche** über den ganzen Text, Ranking nach Relevanz (BM25), unter 10 ms je Suche, meist rund 1 ms. 7 von 7 Testfragen finden das richtige Konzept unter den ersten drei.
- **Deutsche Anfragen:** Ein Glossar (`synonyme.yaml`, 127 Fachbegriffe) ergänzt englische Begriffe. „Rechenzentrum verlassen“ findet „data center exit“, ohne Glossar 0 Treffer. 5 von 5 deutschen Testfragen bestanden.
- Konzept per ID öffnen (auch über alte Pfade: 158 von 158), Links folgen, vorwärts und rückwärts
- 8 Werkzeuge für den Agenten über **MCP**: Bundles auflisten, vorschlagen, suchen, öffnen, Links folgen, Inhaltsverzeichnis, verbinden, trennen

**T2 – Oberfläche für Bid Manager**
- Anmelden als Persona → Thema eintippen (auch deutsch) → passende Bundles werden vorgeschlagen → **„Alle Vorschläge verbinden“**
- Je Bundle: Beschreibung, Team, Größe, Stand und **wie viel davon die Person sehen darf**
- **„Was darf ich sehen?“** (Kopfzeile): Rechte je Bundle, gesperrte Konzepte nach Grund gezählt
- Reiter **„Fragen“**: Chat mit dem Agenten in der Oberfläche, jede Antwort mit Quellen, Quelle per Klick öffnen
- Reiter **„Angebot“**: Ausschreibung hochladen, Agent starten, Ergebnisse A–D ansehen und herunterladen, automatische Prüfung
- Auswahl wirkt **sofort** beim nächsten Werkzeugaufruf: kein CLI, keine Config, kein Neustart. Alternativ per Zuruf im Chat: „Verbinde das SAP-Portfolio“

**T4 – Zugriff**
- Regeln **nur als Daten** in `policy.yaml`. Neue Persona oder Regel = Datei ändern, kein Code
- Eigenes Account: alles · fremdes Account (Konkurrent): Fach- und Systemwissen, **nie vertraulich, keine Personen- und Kontaktdaten** (Zweckbindung) · Portfolios: für alle offen · ohne Account-Team: nur Öffentliches
- Durchsetzung im **Werkzeug**, nicht im Prompt. Die Persona kommt aus der Oberfläche, kein Werkzeug hat einen Persona-Parameter. Das hält auch bei Prompt Injection.
- Gesperrtes ist unsichtbar: weder Titel noch Pfad, Antwort immer „nicht gefunden oder kein Zugriff“
- **Schwärzung:** Namen aus vertraulichen Quellen werden auch in freigegebenen Texten entfernt (Quellen, Fußnoten, Link-Texte)
- **Eigener Suchindex je Persona** aus geschwärztem Text: Gesperrtes beeinflusst weder Treffer noch Reihenfolge
- Persona-Wechsel gesperrt, solange eine Chat-Antwort läuft (sonst liefe sie mit fremden Rechten weiter)
- **Zugriffsprotokoll** je Sitzung: jeder Zugriff mit erlaubt/verweigert und Grund, als JSON exportierbar

## Zahlen für die Folie
| Zahl | Bedeutung |
|---|---|
| 9 Bundles · 592 Konzepte | registriert |
| ~1 ms | pro Suche |
| 1 Klick, 0 Neustarts | Bundles verbinden |
| 10 Proben · 0 Funde | Angriffe als Konkurrent: Suche, Liste, Pfad, `../`, alter Pfad, Links, Namenssuche, Prompt Injection, deutsche Anfrage (`evidence/T4`) |
| 19–21 → 0 von 26 | Nachnamen, die vorher die Trefferreihenfolge für den Konkurrenten verschoben haben (je nach Anfrage), jetzt keiner |
| 300 / 152 | Ferrostahl-Konzepte sichtbar für Delphine (eigenes Team) / Teodoro (Konkurrent) |

## Demo
Ablauf und Sprechtext: `demo-skript.md`.

## Technologie & Quellen
Python · SQLite FTS5 (Standardbibliothek) · MCP Python SDK · Streamlit · PyYAML · OpenCode als Agent · Modell über OpenRouter (Anthropic Claude Haiku 5.5 im T5-Lauf) · Bundles und Ausschreibung vom Case-Partner (unverändert)

## Ehrliche Schwächen
Die aktuelle Liste der drei größten Schwächen steht in `scorecard.md`. Am Tag behoben:
- Freigegebene Texte verrieten Namen aus vertraulichen Interviews → Schwärzung, 0 Namen (`evidence/fallen.md`, Falle 1)
- Ein Name in der Suche konnte die Reihenfolge erlaubter Treffer verschieben → Suchindex je Persona, 0 von 26 (`evidence/T4`)
- Deutsche Fachbegriffe fanden nichts → Glossar (`evidence/T1`)
