<p align="center"><img src="assets/logo/openbrain-logo-transparent.png" alt="OpenBrain by Cumulus Cloud Consulting" width="520"></p>

# OpenBrain – Team Marlon & Jona

> **Case 1 · Capgemini.** Wissen von 3C liegt in vielen einzelnen „Knowledge Bundles“. Unsere Plattform macht daraus einen Katalog, aus dem jede:r per Klick die passenden Bundles mit dem eigenen KI-Agenten verbindet – und der Agent sieht dabei nur, was die Person sehen darf.

## Was die Lösung macht
1. **Anmelden und Bundles wählen.** Im Katalog die eigene Rolle wählen (z. B. Bid Managerin Ferrostahl), ein Thema eintippen. Die Plattform schlägt passende Bundles vor, ein Klick verbindet sie.
2. **Ausschreibung bereitstellen.** Text oder Datei in die Oberfläche geben (im Bereich Angebot oder direkt im Chat). Der Agent liest sie über das Werkzeug `read_input` – im Chat genauso wie beim Angebot.
3. **Fragen im Chat.** Im Reiter „Fragen“ beantwortet der Agent Fragen zu Kunden, Leistungen, Ownern und Preismodellen. Jede Quelle lässt sich direkt öffnen, Rückfragen kennen das Gespräch.
4. **Der Agent kombiniert die Bundles.** Unser Skill `bundles-kombinieren` sucht in allen verbundenen Bundles, verknüpft Kundenwissen mit dem Portfolio und belegt jede Aussage mit ihrer Quelle.
5. **Ergebnis: das Angebot.** A Kundenpräsentation (HTML), B interne Bid Note, C Quellenkarte, D Denkschritte – abgelegt in `solution/ausgaben/` und im Studio der Oberfläche lesbar.
6. **Tokenvorhersage vor dem Klick.** Unter „Quellen“ steht zur aktuellen Auswahl, was ein Angebot bzw. eine Frage voraussichtlich braucht (Tokens, Kosten, Dauer, mit Spanne), auf jeder Bundle-Karte, was dieses Bundle zusätzlich kostet, und eine Tabelle „1 … n Bundles“. Grundlage sind echte gemessene Läufe; jeder neue Lauf wird nachgemessen und verbessert die Schätzung.
7. **Wissensnetz.** Alle Bundles als bewegliches Netz: Punkte anklicken, Konzept lesen, Verlinkungen folgen, nach Bundles filtern, im Netz suchen. Im eigenen Bundle lässt sich ein Konzept direkt bearbeiten; gespeichert wird in die Bundle-Datei, Agent und Suche nutzen sofort den neuen Stand. Gesperrte Konzepte fehlen ganz, auch als Verbindung.
8. **Zugriff ist immer geschützt.** Wer für einen anderen Kunden arbeitet, sieht nichts Vertrauliches und keine Personendaten. Jeder Zugriff steht mit Grund im Protokoll. Oben rechts zeigt „Was darf ich sehen?“ je Bundle, was die Rolle sehen darf, wie viel gesperrt ist und warum.

```
Oberfläche (Streamlit) ──schreibt──▶ Sitzung: Rolle + verbundene Bundles
                                          │ wird bei jedem Aufruf neu gelesen
OpenCode + Skill ──MCP──▶ Werkzeuge ──▶ Zugriffsprüfung (policy.yaml) ──▶ Bundles (registry.yaml)
```

**Warum der Schutz hält:** Die Prüfung sitzt in den Werkzeugen, nicht im Prompt. Der Agent kann seine Rolle nicht ändern und hat keinen Dateizugriff: OpenCode verbietet Lesen außer der Skill-Vorlage und jedes Schreiben (`opencode.json`). Die Ausschreibung liest er über `read_input`, Ergebnisse speichert er über `save_result` – den Ordner bestimmt die Plattform aus der Persona, nie der Agent. So sieht ein Konkurrenz-Team weder fremde Angebote noch Chats (34 Proben + echter Lauf mit Prompt Injection, `evidence/T4`). Rollen und Regeln sind Daten in `policy.yaml`, neue Bundles ein Eintrag in `registry.yaml` – ohne Codeänderung. Wer bearbeiten darf, steht ebenfalls in `policy.yaml` (`edit:`, Standard: jedes Team nur sein eigenes Bundle); jede Änderung steht mit Persona im Protokoll. Das Wissensnetz gibt es nur in der Oberfläche, nicht als Werkzeug für den Agenten.

## Starten
```bash
python3 -m venv .venv && source .venv/bin/activate   # Windows: python -m venv .venv; .venv\Scripts\Activate.ps1
pip install -r requirements.txt
streamlit run solution/app.py     # Katalog und Studio im Browser
opencode                          # Agent, im Repo-Ordner starten (braucht einen Modell-Key)
```
Alles im Repo-Ordner mit aktivierter `.venv` starten, dann findet OpenCode unseren MCP-Server.

Nützlich:
- Bundle registrieren: `cd solution && python -m kb.cli add portfolio/sap ../bundles/portfolio/sap`
- Suchen als Rolle: `python -m kb.cli search "clean core" --persona teodoro-landvik`
- Angebot + Gegentest erzeugen und prüfen: `python solution/evidence/run_t5.py --model <anbieter/modell>`

## Wo liegt was
| | |
|---|---|
| `solution/app.py` | Oberfläche (Katalog, Eingabe, Studio, Zugriffsprotokoll) |
| `solution/ui/chat.py` | Chat mit dem Agenten (Fragen, Rückfragen, Quellen öffnen) |
| `solution/ui/preise.py` | Preisprüfung: Tagessätze gegen die 3C-Spannen, Freigabestufe für den Vertragswert (Werte aus den Bundles) |
| `solution/ui/tokens.py` | Tokenvorhersage: misst Läufe in der OpenCode-Datenbank nach, schätzt Tokens/Kosten aus dem sichtbaren Wissen der gewählten Bundles (Startwerte: `evidence/token-messungen.json`) |
| `solution/ui/graph.py` · `graph_js.js` | Wissensnetz: Netz (Canvas, eigene Physik), Detailansicht, Bearbeiten |
| `solution/ui/rechte.py` | „Was darf ich sehen?“: Rechte der Persona je Bundle, gesperrte Konzepte nach Grund gezählt |
| `solution/kb/` | Plattform: Bundles laden, Suche, Zugriffsprüfung, Schwärzung, MCP-Server |
| `solution/policy.yaml` · `registry.yaml` · `synonyme.yaml` | Rollen und Regeln · registrierte Bundles · Glossar Deutsch→Englisch für die Suche |
| `solution/.opencode/skills/` | Skill `bundles-kombinieren` |
| `solution/evidence/T1–T5` | Nachweise je Aufgabe, aus echten Läufen erzeugt |
| `solution/evidence/T4/zugriffsregel.md` | Zugriffsregel auf einer Seite |
| `solution/evidence/fallen.md` | Fallen in den Daten und wie wir damit umgehen |
| `pitch/scorecard.md` | eigene Scorecard und drei größte Schwächen |

## Quellen & Hilfsmittel
Laut Event-Regeln werden alle externen Quellen, Modelle, Assets und bestehender Code benannt.

- **Produktcode:** komplett am 5.12.2026 vor Ort geschrieben.
- **Vorbereitet (kein Produktcode):** Workflow-Anleitungen für unseren KI-Coding-Assistenten in `.claude/skills/` und `CLAUDE.md` (Ablauf, Designregeln, Pitch-Vorlage, Git-Regeln) sowie `docs/` und `pitch/`.
- **KI-Werkzeuge beim Entwickeln:** Claude Code (Anthropic) _(+ weitere am Tag ergänzen)_
- **Modelle in der Lösung:** Google Gemini 3.8 Flash über OpenRouter (`google/gemini-3.8-flash`), aufgerufen von OpenCode, für Chat, Angebot (T5) und Skill-Fragen (T3) – damit sind die aktuellen Nachweise erzeugt. Frühere Läufe: Anthropic Claude Haiku 5.5 (`anthropic/claude-haiku-5.5`). Modell kommt aus `LLM_MODEL` in `.env`.
- **Bibliotheken:** PyYAML, MCP Python SDK (`mcp`), Streamlit (inkl. Custom Components v2 für das Wissensnetz), SQLite FTS5 (Python-Standardbibliothek)
- **Agent-Harness:** OpenCode (vom Case-Partner bereitgestellt). Skill-Format und Rechte laut opencode.ai/docs
- **Token-Messwerte:** aus OpenCodes lokaler Datenbank (`~/.local/share/opencode/opencode.db`, nur lesend); Kosten so, wie OpenRouter sie meldet. Umrechnung Zeichen → Tokens mit der Faustregel „4 Zeichen ≈ 1 Token“
- **Design:** Aufbau mit drei Spalten (Quellen | Eingabe | Studio), Panels und Studio-Kacheln mit farbigen Symbolen, inspiriert von Google NotebookLM; Optik des Wissensnetzes angelehnt an die Graph-Ansicht von Roam Research. Eigene Umsetzung, kein Code und keine Assets übernommen. Symbole: Material Symbols (Google, in Streamlit enthalten)
- **Logo und Name „OpenBrain“:** vom Team erstellt (`assets/logo/`)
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
