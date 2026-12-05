# START Stuttgart AI Hackathon × Capgemini – Team Marlon & Jona

> **Case:** 1 · Proposal Intelligence (Capgemini) · **Ein Satz:** _(Problem und Lösung in einem Satz)_

## Starten
```bash
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
.venv/bin/streamlit run solution/app.py        # Bundle-Katalog (Persona wählen, Bundles verbinden)
opencode                                         # im Repo-Ordner starten – nutzt die Bundles über MCP (opencode.json)
```

Bundle registrieren (Betreiber, keine Codeänderung): `cd solution && ../.venv/bin/python -m kb.cli add portfolio/sap ../bundles/portfolio/sap`
Prüfen: `../.venv/bin/python -m kb.cli list` · `../.venv/bin/python -m kb.cli search "clean core" --persona delphine-achterberg`

## Was die Lösung macht
_(am Tag eintragen: Kern-Workflow in 3–5 Schritten)_

## Quellen & Hilfsmittel
Laut Event-Regeln werden alle externen Quellen, Modelle, Assets und bestehender Code benannt.

- **Produktcode:** komplett am 5.12.2026 vor Ort geschrieben.
- **Vorbereitet (kein Produktcode):** Workflow-Anleitungen für unseren KI-Coding-Assistenten in `.claude/skills/` und `CLAUDE.md` (Ablauf, Designregeln, Pitch-Vorlage, Git-Regeln) sowie `docs/` und `pitch/`.
- **KI-Werkzeuge beim Entwickeln:** Claude Code (Anthropic) _(+ weitere am Tag ergänzen)_
- **Modelle in der Lösung:** _(z. B. über OpenRouter: anbieter/modell)_
- **Bibliotheken:** PyYAML, MCP Python SDK (`mcp`), Streamlit, SQLite FTS5 (Python-Standardbibliothek)
- **Agent-Harness:** OpenCode (vom Case-Partner bereitgestellt)
- **Daten:** Knowledge Bundles (OKF 0.2) und Ferrostahl-RfP vom Case-Partner Capgemini, unverändert in `bundles/` und `challenge/`

---

## Arbeiten im Team

### Einrichten (jeder einmal)
1. Repo klonen und in VS Code öffnen, Claude Code starten.
2. `.env.example` kopieren → `.env`, Keys eintragen (wird nie committet).
3. In Claude Code `/` eintippen – die Skills müssen erscheinen.

### OpenRouter-Key (bekommen wir um 11:35)
**Im eigenen Code** (OpenAI-kompatibel): in `.env` `OPENROUTER_API_KEY=sk-or-…` und `LLM_MODEL=anbieter/modell`, Base-URL `https://openrouter.ai/api/v1`.

**Claude Code selbst über OpenRouter laufen lassen** (schont das Claude-Abo): Datei `.claude/settings.local.json` anlegen (wird nicht committet):
```json
{
  "env": {
    "ANTHROPIC_BASE_URL": "https://openrouter.ai/api",
    "ANTHROPIC_AUTH_TOKEN": "sk-or-…",
    "ANTHROPIC_API_KEY": ""
  }
}
```
Claude Code neu starten, mit `/status` prüfen (Base-URL muss `openrouter.ai` zeigen). Bei Anthropic-Modellen bleiben. Klappt es nicht: Datei löschen → läuft wieder übers Abo.

### Skills (`.claude/skills/`)
| Skill | Wofür | Wann |
|---|---|---|
| `challenge-briefing` | Infos vom Event in `briefing.md` sammeln (3 Cases sind vorbefüllt) | Sobald etwas Neues kommt |
| `ideen-bewertung` | Case wählen → 3 Ideen bewerten → Plan für uns zwei | 10:45–12:15 |
| `apple-design` | Designregeln für Oberfläche und Deck | Bei UI- und Deck-Arbeit |
| `demo-daten` | Beispiel- und Testdaten | Wenn Daten fehlen / für Tests |
| `ki-agent` | Agenten mit Werkzeugen | Wenn mehrere Schritte nötig sind |
| `business-case` | Nutzen in Zahlen | Vor dem Pitch |
| `pitch-deck` | HTML-Deck im Apple-Look + Sprechtext (6 Min.) | Nach dem Feature-Freeze |
| `jury-qa` | Kritische Fragen vorbereiten | Nach dem Pitch-Entwurf |
| `demo-check` | Demo- und Abgabe-Check | Vor der Abgabe |
| `git-sync` | Branches zusammenführen, Sicherungspunkte, Rollback | Alle 60–90 Min. (nur manuell) |
| `review` | Code-Review vor dem Merge in main | Vor jedem Merge |

### Ablauf am Tag
Siehe `docs/ablaufplan.md`. Kurz: Cases → `/challenge-briefing` → `/ideen-bewertung` → Office Hours 13:00 → bauen → 18:30 Freeze → `/demo-check` → `/business-case` → `/pitch-deck` → `/jury-qa` → **Abgabe bis 19:45**.

### Plan für Morgen / Vorgehen
1. Notizen machen, alles zum Case aufschreiben + offene Punkte und Fragen notieren und direkt klären  (Jona und Marlon)
2. Idee entwickeln / Brainstormen, das gesamte Vorgehen planen (Jona und Marlon)
3. Produkte genau spezifizieren, alle Features, alles so geanu wie möglich aufschreiben, so das man es sinnvoll aufteilen kann (Jona und Marlon)
4. AI Teilt basierend auf dem Plan die Aufgaben zu
5. Aufgaben umsetzen und dann jeweils mit Review Skill prüfen und auch menschliche Prüfung besonders bei Design / Optik und Funktion sowie Business Case
6. Uhrzeit für Featrue Freeze festlegen; ab da nichts neues mehr, fertigstellen und pitch vorbereiten.

### Git-Regeln
- `main` ist immer demo-fähig, jeder auf eigenem Branch, oft mergen (`/git-sync`)
- `.env` und `.claude/settings.local.json` niemals committen
- Vor 20:00: Repo öffentlich schalten (Settings → Danger Zone → Change visibility)
