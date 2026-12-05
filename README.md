<p align="center"><img src="assets/logo/openbrain-logo-transparent.png" alt="OpenBrain by Cumulus Cloud Consulting" width="520"></p>

# OpenBrain – Team Marlon & Jona

> **Case 1 · Capgemini.** Ein Katalog für die Knowledge Bundles von 3C: Passende Bundles mit einem Klick mit dem eigenen KI-Agenten verbinden. Der Agent sieht dabei nur, was die Person sehen darf.

Alle Daten in diesem Repo sind künstlich (Szenario der Aufgabe, siehe [CASE.md](CASE.md)).

## Was die Lösung macht
- **Katalog (T1, T2):** Rolle wählen, Thema eintippen (auch auf Deutsch), vorgeschlagene Bundles verbinden. Ohne CLI, Config oder Neustart. Vor dem Start wird geschätzt, wie viele Tokens und welche Kosten ein Lauf braucht.
- **Chat und Angebot (T3, T5):** Der Agent kombiniert alle verbundenen Bundles (Skill `bundles-kombinieren`), nennt zu jeder Aussage die Quelle und erstellt aus der Ausschreibung A Präsentation, B Bid Note, C Quellenkarte und D Denkschritte.
- **Wissensnetz:** Alle Bundles als Netz zum Durchsuchen. Konzepte im eigenen Bundle lassen sich direkt bearbeiten.
- **Zugriffsschutz (T4):** Die Prüfung steckt in den Werkzeugen, nicht im Prompt (`policy.yaml`). Jede Persona sucht in einem eigenen Index nur mit dem, was sie sehen darf. Jeder Zugriff wird mit Grund protokolliert. Der Agent hat keinen eigenen Dateizugriff.

```
Oberfläche (Streamlit) ──▶ Sitzung: Rolle + Bundles
OpenCode + Skill ──MCP──▶ Werkzeuge ──▶ Zugriffsprüfung (policy.yaml) ──▶ Bundles (registry.yaml)
```

## Starten
Voraussetzungen: Python 3.12, [OpenCode](https://opencode.ai) und ein OpenRouter-Key.

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env              # OPENROUTER_API_KEY eintragen (LLM_MODEL ist vorbelegt)
streamlit run solution/app.py     # Oberfläche, dann http://localhost:8501 öffnen
```

Chat und Angebot starten OpenCode aus der Oberfläche heraus und geben den Key aus `.env` weiter. OpenCode wird auch gefunden, wenn es nicht im PATH liegt, sondern am Standardort `~/.opencode/bin`. Ohne Key startet die Oberfläche trotzdem; Katalog, Wissensnetz und Zugriffe funktionieren, nur Chat und Angebot melden den fehlenden Key.

Wer OpenCode direkt im Terminal nutzt, startet `opencode` im Repo-Ordner mit aktiver `.venv`, nachdem der Key gesetzt ist (`export OPENROUTER_API_KEY=…` oder `opencode auth login`). Werkzeuge, Skill und Rechte kommen aus [opencode.json](opencode.json).

### So probiert man es aus
1. **Anmelden:** eine Persona wählen, z. B. Delphine Achterberg (Bid Managerin Ferrostahl) oder Teodoro Landvik (AluTech, Wettbewerber).
2. **Bundles verbinden:** im Bereich „Bundles“ ein Thema eintippen, z. B. „SAP HANA Migration Festpreis“, und die Vorschläge verbinden.
3. **Fragen:** auf der Startseite im Chat, z. B. „What are our USPs for the Ferrostahl RfP, and what should be our strategy?“. Jede Aussage nennt ihre Quelle.
4. **Angebot:** im Bereich „Angebot“ die Ausschreibung (`challenge/ferrostahl-rfp.md`) hochladen und A–D erzeugen lassen.
5. **Zugriff prüfen:** dieselbe Frage als Teodoro stellen. Unter „Zugriffe“ steht, was erlaubt und was verweigert wurde und warum.

Bundle hinzufügen und weitere Befehle: [solution/README.md](solution/README.md).

## Wo was liegt

| | |
|---|---|
| [solution/](solution/README.md) | Code, Konfiguration und Übersicht der Abgabe |
| [solution/evidence/](solution/evidence/) | Nachweise je Aufgabe T1–T5, aus echten Läufen |
| [solution/evidence/T4/zugriffsregel.md](solution/evidence/T4/zugriffsregel.md) | Zugriffsregel auf einer Seite, technisch in `solution/policy.yaml` |
| [solution/evidence/T4/access-log-teodoro.json](solution/evidence/T4/access-log-teodoro.json) | Exportiertes Zugriffsprotokoll |
| [solution/evidence/T5/](solution/evidence/T5/README.md) | Angebot A–D als Delphine Achterberg und Gegentest als Teodoro Landvik |
| [solution/evidence/fallen.md](solution/evidence/fallen.md) | Fallen in den Daten |
| [pitch/](pitch/) | Präsentation, Scorecard und unsere drei größten Schwächen |
| [challenge/](challenge/README.md), [bundles/](bundles/README.md) | Aufgabe und Daten der Veranstalter, unverändert |
| [docs/](docs/README.md) | Unsere Arbeitsnotizen vom Tag |

## Quellen & Hilfsmittel
- **Produktcode:** komplett am 5.12.2026 vor Ort geschrieben. Vorab vorbereitet waren nur Anleitungen für den Coding-Assistenten (`.claude/`, `CLAUDE.md`), der Ablaufplan (`docs/ablaufplan.md`) und leere Vorlagen für Demo-Skript, Pitch und Jury-Checkliste in `pitch/`.
- **KI beim Entwickeln:** Claude Code (Anthropic)
- **Modell in der Lösung:** Google Gemini 3.8 Flash über OpenRouter (`google/gemini-3.8-flash`). Alle Nachweis-Läufe (T3, T5) liefen damit. In der Oberfläche zusätzlich wählbar: Claude Haiku 5.5 und Claude Sonnet 5.5 (`solution/modelle.yaml`).
- **Bibliotheken und Werkzeuge:** OpenCode (vom Case-Partner), Streamlit, PyYAML, MCP Python SDK, SQLite FTS5 (in Python enthalten). Für das Pitch-Deck: python-pptx (`pitch/build_deck.py`, nicht in `requirements.txt`, weil die Lösung es nicht braucht)
- **Design:** Layout inspiriert von Google NotebookLM, Wissensnetz von Roam Research. Eigene Umsetzung, Symbole aus Material Symbols (in Streamlit enthalten). Logo vom Team.
- **Daten:** Knowledge Bundles und Ferrostahl-Ausschreibung von Capgemini, unverändert in `bundles/` und `challenge/`
