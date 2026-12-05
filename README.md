<p align="center"><img src="assets/logo/openbrain-logo-transparent.png" alt="OpenBrain by Cumulus Cloud Consulting" width="520"></p>

# OpenBrain – Team Marlon & Jona

> **Case 1 · Capgemini.** Ein Katalog für die Knowledge Bundles von 3C: Passende Bundles mit einem Klick mit dem eigenen KI-Agenten verbinden. Der Agent sieht dabei nur, was die Person sehen darf.

## Was die Lösung macht
- **Katalog:** Rolle wählen, Thema eintippen, vorgeschlagene Bundles verbinden. Vor dem Start wird geschätzt, wie viele Tokens und welche Kosten ein Lauf braucht.
- **Chat und Angebot:** Der Agent kombiniert alle verbundenen Bundles (Skill `bundles-kombinieren`), nennt zu jeder Aussage die Quelle und erstellt aus der Ausschreibung A Präsentation, B Bid Note, C Quellenkarte und D Denkschritte.
- **Wissensnetz:** Alle Bundles als Netz zum Durchsuchen. Konzepte im eigenen Bundle lassen sich direkt bearbeiten.
- **Zugriffsschutz:** Die Prüfung steckt in den Werkzeugen, nicht im Prompt (`policy.yaml`). Jeder Zugriff wird mit Grund protokolliert. Der Agent hat keinen eigenen Dateizugriff.

```
Oberfläche (Streamlit) ──▶ Sitzung: Rolle + Bundles
OpenCode + Skill ──MCP──▶ Werkzeuge ──▶ Zugriffsprüfung (policy.yaml) ──▶ Bundles (registry.yaml)
```

## Starten
```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env              # OPENROUTER_API_KEY und LLM_MODEL eintragen
streamlit run solution/app.py     # Oberfläche
opencode                          # Agent, im Repo-Ordner starten
```

## Nachweise
| | |
|---|---|
| `solution/evidence/T1–T5` | Nachweise je Aufgabe, aus echten Läufen |
| `solution/evidence/T5` | Angebot A–D und Gegentest AluTech |
| `solution/evidence/T4` | Zugriffsregel, Zugriffsprotokoll, Proben mit Prompt Injection |
| `solution/policy.yaml` | Rollen und Zugriffsregeln |
| `solution/evidence/fallen.md` | Fallen in den Daten |
| `pitch/scorecard.md` | Eigene Scorecard und drei größte Schwächen |

## Quellen & Hilfsmittel
- **Produktcode:** komplett am 5.12.2026 vor Ort geschrieben. Vorab vorbereitet waren nur Anleitungen für den Coding-Assistenten (`.claude/`, `CLAUDE.md`, `docs/`).
- **KI beim Entwickeln:** Claude Code (Anthropic)
- **Modell in der Lösung:** Google Gemini 3.8 Flash über OpenRouter (`google/gemini-3.8-flash`). Frühere Läufe liefen mit Claude Haiku 5.5.
- **Bibliotheken und Werkzeuge:** OpenCode (vom Case-Partner), Streamlit, PyYAML, MCP Python SDK, SQLite FTS5
- **Design:** Layout inspiriert von Google NotebookLM, Wissensnetz von Roam Research. Eigene Umsetzung, Symbole aus Material Symbols. Logo vom Team.
- **Daten:** Knowledge Bundles und Ferrostahl-Ausschreibung von Capgemini, unverändert in `bundles/` und `challenge/`
