# solution – OpenBrain (Team Marlon & Jona)

Hier liegt alles, was wir abgeben: Code, Konfiguration und Nachweise. Starten und Überblick stehen in der [README im Hauptordner](../README.md).

## Abgabe nach „What to hand in“

| Gefordert | Wo |
|---|---|
| Code und Konfiguration, README mit Start | dieser Ordner, Start: [README](../README.md#starten) |
| `evidence/` mit einem Unterordner je Aufgabe | [T1](evidence/T1/README.md) · [T2](evidence/T2/README.md) · [T3](evidence/T3/README.md) · [T4](evidence/T4/README.md) · [T5](evidence/T5/README.md) |
| Zugriffsregel | [evidence/T4/zugriffsregel.md](evidence/T4/zugriffsregel.md) (eine Seite), technisch: [policy.yaml](policy.yaml) |
| Exportiertes Zugriffsprotokoll | [evidence/T4/access-log-teodoro.json](evidence/T4/access-log-teodoro.json), dazu je T5-Lauf ein `access-log.json` |
| T5: A Präsentation (HTML), B Bid Note, C Quellenkarte | [evidence/T5/delphine-achterberg/](evidence/T5/delphine-achterberg/), dazu D Denkschritte |
| T5: Gegentest als AluTech-Bid-Manager | [evidence/T5/teodoro-landvik/](evidence/T5/teodoro-landvik/) |
| Fallen in den Daten | [evidence/fallen.md](evidence/fallen.md) |

## Aufbau

| Datei / Ordner | Inhalt |
|---|---|
| `app.py` | Oberfläche (Streamlit): Persona wählen, Bundles suchen und verbinden, Chat, Angebot A–D, Wissensnetz, Zugriffe |
| `kb/registry.py` | Liest `registry.yaml`, baut den Volltextindex (SQLite FTS5, BM25) |
| `kb/access.py`, `kb/redact.py` | Zugriffsprüfung nach `policy.yaml`, Schwärzung gesperrter Spuren |
| `kb/persona_index.py` | eigener Suchindex je Persona, nur mit Konzepten, die sie sehen darf |
| `kb/tools.py` | die Werkzeuge des Agenten (Suchen, Öffnen, Links, Listen, Verbinden) mit Prüfung und Protokoll |
| `kb/mcp_server.py` | stellt die Werkzeuge über MCP für OpenCode bereit (eingetragen in `../opencode.json`) |
| `kb/session.py` | Sitzung: Persona und verbundene Bundles, geschrieben von der Oberfläche |
| `kb/cli.py` | Bundles registrieren und Plattform prüfen (für Betreiber) |
| `ui/` | Teile der Oberfläche: Chat, Angebot, Prüfung, Preise, Wissensnetz, Rechte, Läufe, Texte DE/EN |
| `.opencode/skills/bundles-kombinieren/` | der Skill des Agenten und die HTML-Vorlage für die Präsentation A |
| `registry.yaml` | registrierte Bundles |
| `policy.yaml` | Personas und Zugriffsregeln |
| `synonyme.yaml` | Glossar Deutsch → Englisch für die Suche |
| `modelle.yaml` | Modelle, die in der Oberfläche wählbar sind |
| `evidence/` | Nachweise und die Skripte, die sie erzeugen |
| `ausgaben/` | Arbeitsordner für Ergebnisse aus der Oberfläche, je Persona ein Unterordner |

Zur Laufzeit entstehen `.state/` (Sitzung, Protokoll), `eingaben/` (hochgeladene Ausschreibungen) und Verläufe in `ausgaben/`. Sie stehen in `.gitignore`, weil sie Kundendaten enthalten können.

## Bundle hinzufügen (Aufgabe 1)

```bash
cd solution
python -m kb.cli add portfolio/robotics ../bundles/portfolio/robotics   # optional --team, --description
python -m kb.cli list
```

Das ist ein Eintrag in `registry.yaml`, kein Code. Er gilt beim nächsten Werkzeugaufruf, ohne Neustart.

## Nachweise neu erzeugen

Im Repo-Ordner, `.venv` aktiv:

```bash
python solution/evidence/make_evidence.py   # T1, T2, T4 (ohne KI)
python solution/evidence/probe_dateien.py   # T4, Proben gegen Dateizugriff (ohne KI)
python solution/evidence/run_t3.py          # T3, fünf Fragen über OpenCode (kostet Guthaben)
python solution/evidence/run_t5.py          # T5, Angebot und Gegentest über OpenCode (kostet Guthaben, 7–10 Min. je Lauf)
```

`--nur-pruefen` prüft bei `run_t3.py` und `run_t5.py` nur die vorhandenen Ergebnisse, ohne neuen Lauf.
