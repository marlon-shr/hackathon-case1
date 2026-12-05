# Hackathon – Regeln für Claude Code

## Kontext
- Event: START Stuttgart AI Hackathon × Capgemini, Sa 5.12.2026, Hacking 11:35–20:00, Pitch ab 20:10.
- Zweierteam (Marlon & Jona), ein Case von dreien – Details, Kriterien und Zeitplan in `.claude/skills/challenge-briefing/briefing.md`.
- Sprache: Deutsch (Event, Pitch, Kommentare). Code-Bezeichner dürfen englisch sein.
- Ziel: **eine funktionierende Kernlösung**, die genau die Bewertungskriterien des gewählten Cases trifft. Wenige Dinge, die zuverlässig laufen, schlagen viele halbfertige.

## Wichtigste Regel des Events
- **„Everything is built today and on site.“** Aller Produktcode entsteht am 5.12. vor Ort. Keine Code-Vorlagen aus anderen Projekten kopieren.
- **Externe Quellen, Modelle, Bibliotheken, Daten und Assets immer benennen** → Abschnitt „Quellen & Hilfsmittel“ in der README laufend pflegen.
- Nur freigegebene Daten, APIs und Systeme nutzen. Keine Zugangsdaten in Git, Folien oder Chats.

## Stack (am Tag festlegen, dann nicht mehr wechseln)
- Standard: **Python**. Oberfläche nur, wenn der Case sie verlangt (Case 2: ausdrücklich *kein* Frontend).
- Für eine schnelle Oberfläche: Streamlit. Für ML: scikit-learn, Optuna, MLflow (Case 3 nennt sie).
- **Alle KI-Aufrufe in genau einer Datei bündeln** (z. B. `llm.py`), Anbieter/Modell/Key nur aus `.env`.
- KI-Zugang im Code über **OpenRouter** (OpenAI-kompatibel): `base_url="https://openrouter.ai/api/v1"`, Key aus `OPENROUTER_API_KEY`, Modell im Format `anbieter/modell` aus `LLM_MODEL`.
- Abhängigkeiten in `requirements.txt` (oder `pyproject.toml`), Startbefehl im README unter „Starten“.
- Docker nur, wenn der Case „deploybar“ verlangt (Case 3) oder es Zeit spart.

## Arbeitsweise
- Kleine Schritte: nach jeder Änderung muss die Lösung weiterhin starten bzw. die Tests laufen.
- Kein Over-Engineering: keine Datenbank, kein Login, keine Microservices – außer der Case verlangt es (Case 1: Zugriffsschutz auf Bundles ist Teil der Bewertung).
- Fehler abfangen und verständlich melden, damit die Demo nie mit einem Traceback abstürzt.
- Teure KI-Aufrufe cachen (spart Tokens – bei Case 3 ist Token-Effizienz ein Bewertungskriterium).
- Fallen in den Daten (Duplikate, Widersprüche, fehlende Werte, Prompt-Injections, sensible Daten) **sichtbar melden statt still glätten**.

## Git
- `main` ist immer demo-fähig.
- Jeder arbeitet auf eigenem Branch (`marlon/...`, `jona/...`), häufig mergen (`/git-sync`, nur manuell).
- Kurze Commit-Nachrichten auf Deutsch.
- Am Ende muss das Repo für die Jury erreichbar sein (öffentlich schalten vor 20:00).

## Skills in diesem Repo (`.claude/skills/`)
**Immer zuerst `challenge-briefing/briefing.md` lesen** – dort stehen Cases, Kriterien, Zeiten.
- `challenge-briefing` – alle Infos vom Event sammeln
- `ideen-bewertung` – Case wählen, 3 Ideen bewerten, Plan für 2 Personen
- `apple-design` – Designregeln für Oberfläche (v. a. Case 1) und Pitch-Deck
- `demo-daten` – Beispiel- und Testdaten erzeugen
- `ki-agent` – Agenten mit Werkzeugen bauen
- `business-case` – Nutzen in Zahlen
- `pitch-deck` – HTML-Deck im Apple-Look + Sprechtext (6 Minuten)
- `jury-qa` – kritische Jury-Fragen vorbereiten
- `demo-check` – Demo- und Abgabe-Check
- `git-sync` – sauber mergen, Sicherungspunkte, Rollback (nur manuell)
- `review` – Code-Review vor dem Merge in main
