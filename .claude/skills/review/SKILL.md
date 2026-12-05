---
name: review
description: Code-Review der eigenen Änderungen (Branch-Diff gegen main) vor dem Mergen – prüft Bugs, Absturzstellen und die Projektregeln aus CLAUDE.md (zentrale KI-Datei, Fehlerbehandlung, Keys, Quellenangaben), optional mit kleinem Aufräumen. Nutzen vor jedem Merge in main oder wenn der Teampartner um ein Review bittet.
---

# Review

Ziel: `main` bleibt demo-fähig. Schnell und pragmatisch – keine Stilkritik, nur was die Demo gefährdet, gegen die Regeln verstößt oder Bewertungspunkte kostet.

## 1. Umfang bestimmen
- Standard: `git diff main...HEAD` plus nicht committete Änderungen (`git status`, `git diff`).
- Wenn ein Branch oder Dateien genannt werden: nur diese prüfen.
- `.claude/skills/challenge-briefing/briefing.md` überfliegen – gewählter Case und seine Bewertungskriterien.
- Geänderte Dateien ganz lesen, nicht nur die Diff-Zeilen.

## 2. Prüfen

**Korrektheit & Absturzstellen**
- Logikfehler, falsche Variablen, vergessene Rückgabewerte
- Leere oder fehlende Eingaben, fehlende Dateien, `None`, leere DataFrames
- LLM-Antworten: ungültiges JSON, leere Antwort, Timeout, Rate-Limit
- Bei Streamlit: Session-State-Fehler, Widgets ohne eindeutigen `key`, unnötige Reruns

**Projektregeln (CLAUDE.md)**
- KI-Aufrufe nur über die zentrale KI-Datei, Modell/Key nur aus `.env`
- Fehler abgefangen und verständlich gemeldet – nie ein Traceback in der Demo
- Fallen in den Daten werden gemeldet statt still geglättet
- Neue Pakete in `requirements.txt` (bzw. `pyproject.toml`)
- Keine API-Keys im Code, `.env` und `.claude/settings.local.json` nicht committet
- Neue externe Bibliotheken, Modelle, Daten in README „Quellen & Hilfsmittel“ ergänzt
- Kommentare auf Deutsch, keine Platzhalter oder TODOs im Demo-Pfad
- Kein Over-Engineering ohne Anlass im Case

**Merge-Fähigkeit**
- Konflikte absehbar? `git fetch` und `git diff HEAD...origin/main --stat`

## 3. Ausgabe
Liste nach Schwere, jeweils mit `datei:zeile`, Problem und konkretem Fix:
- 🔴 blockiert den Merge (Absturz, Bug im Demo-Pfad, Key im Code, Regelbruch)
- 🟡 sollte behoben werden
- 🟢 Hinweis, optional

Abschluss in einem Satz: **Merge ok** oder **Erst 🔴 beheben**.

## 4. Beheben
- 🔴-Punkte erst nach Rückfrage beheben – es ist Teamcode.

## 5. Aufräumen (optional)
Nur wenn keine 🔴-Punkte offen sind und nur **vor** dem Feature-Freeze.

**Erlaubt**, nur im eigenen Diff:
- Toten Code und auskommentierte Reste entfernen
- Debug-`print`s und Testausgaben löschen
- Doppelten Code zu einer Funktion zusammenfassen
- Unklare Namen umbenennen

**Nicht erlaubt:**
- Dateien umstrukturieren oder verschieben
- Neue Abstraktionen, Klassen oder Schichten einführen
- Code außerhalb des eigenen Diffs anfassen (Merge-Konflikte mit dem Partner)

Vorschläge als 🟢-Liste zeigen und erst nach Rückfrage umsetzen. Für gründliches Aufräumen separat `/simplify` nutzen.

## 6. Abschließen
- Nach jeder Änderung: Syntax-Check mit `python -m compileall -q .` (funktioniert in jedem Terminal) und den Startbefehl aus der README („Starten“) einmal ausführen.
- Zum Schluss nur empfehlen: „Jetzt /git-sync ausführen“ – git-sync nicht selbst starten.
