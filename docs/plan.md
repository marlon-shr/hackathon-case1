# Plan Case 1 – Proposal Intelligence

Stand: 5.12., Mittag. Grundlage: [ueberblick.md](ueberblick.md). Alles, was wir bauen, liegt in `solution/`.

## Entscheidungen (fest)
- **Agent = OpenCode** (Key ist da). Unsere Plattform stellt OpenCode Werkzeuge per **MCP-Server** bereit: Bundles auflisten, suchen, Konzept öffnen, Links folgen.
- **Oberfläche = Streamlit** im Stil von NotebookLM (eigenes Design im Apple-Stil, im Pitch: „inspiriert von NotebookLM“).
- **Persona wird in der Oberfläche gewählt**, nicht im Chat. Ein Wechsel der Persona startet eine neue Sitzung (neuer Chat, neues Log). Personas und Regeln stehen in `policy.yaml`, **nie im Code**.
- **Zugriffsregel:** Konkurrenz-Bundle = nur public + internal, **ohne Personen- und Kontaktdaten** (DSGVO, Zweckbindung), **nie confidential**. Die eigenen Account-Bundles und alle Portfolios sind voll sichtbar. Die neue Person ohne Team sieht nur public.
- **Eingabe offen:** Ausschreibung oder Situation als Text einfügen oder als `.md`/`.txt` hochladen. Wir bauen **nicht** auf die Struktur der Ferrostahl-Ausschreibung (R1–R11, Lose), Anforderungen werden allgemein herausgezogen.

## So sieht es aus (eine Seite, drei Spalten)

```
┌ Kopf: Produktname ·············· Angemeldet als: [Delphine Achterberg · Ferrostahl ▾] ┐
├─ Quellen ───────────┬─ Chat ─────────────────────────┬─ Studio ──────────────────────┤
│ Suche: [ HANA … ]   │ Fragen an den Agenten,          │ [Angebotspräsentation]         │
│ Vorschläge          │ Antworten mit Quellen           │ [Interne Bid Note]             │
│ ☑ account/ferro…    │ (USPs, Faktenfragen, Strategie) │ [Quellenkarte]                 │
│ ☑ portfolio/sap     │                                 │ [Anforderungs-Check]           │
│ ☐ portfolio/web     │ Ausschreibung hochladen/einfüg. │ [Zugriffslog]                  │
│ Karte: Team, Größe, │                                 │ (opt.) [Lösungs-Mindmap]       │
│ Aktualität          │                                 │ Erzeugte Ergebnisse (Liste)    │
└─────────────────────┴─────────────────────────────────┴────────────────────────────────┘
Nebenansicht: Konzept lesen (nur lesen, gefiltert), Links folgen
```

- **Quellen (T2):** Bundle-Katalog mit Beschreibung, Team, Größe und Aktualität. Suchfeld für ein Thema → passende Bundles werden vorgeschlagen. Häkchen = mit OpenCode verbunden, ohne Neustart. Der Agent nutzt **nur** angehakte Bundles.
- **Chat (T3):** USPs, Faktenfragen („Who owns 3C.RISEPath?“), neue Situationen. Jede Aussage hat eine Quelle, Lücken werden benannt, „steht in den Bundles“ ist von „unsere Empfehlung“ getrennt, und der Agent schlägt fehlende Bundles vor.
- **Studio (T5):** Ein Klick erzeugt **A** die HTML-Präsentation, **B** die interne Bid Note und **C** die Quellenkarte. Dazu kommen ein Anforderungs-Check (Position, Beleg, Preis in 3C-Spannen, nichts Vertrauliches in A) und das Zugriffslog (T4). Quellen lassen sich abwählen oder per Stichwort Alternativen suchen, die Denkschritte sind sichtbar.
- **Negativtest:** gleicher Lauf als Teodoro (AluTech), dabei darf nichts Vertrauliches von Ferrostahl auftauchen.

**Gestrichen:** Bundles bearbeiten (verboten), Organigramm, Score aus früheren Angeboten (keine Daten), Audio, Video, Quiz.

## Architektur

```
Streamlit (app.py) ──schreibt──▶ session.json  {session_id, persona, bundles[]}
                                       │ liest bei JEDEM Aufruf
OpenCode ──MCP──▶ mcp_server.py ──▶ core/access.py (policy.yaml, Filter, Log)
                                       └──▶ core/registry.py + core/search.py (registry.yaml → bundles/)
```

- Die Persona kommt **nur** aus `session.json` (wird von der Oberfläche geschrieben). Es gibt kein Werkzeug, mit dem der Agent sie ändern kann. Deshalb hält der Schutz auch bei Prompt Injection.
- Der Filter sitzt **vor** Suche, Trefferliste, Titeln, Links und Öffnen. Gesperrte Konzepte sind für die Werkzeuge unsichtbar.
- Ordner: `solution/core/` (Python-Paket, **nicht** `platform` nennen, das ist ein Standardmodul), `solution/config/registry.yaml` und `policy.yaml`, `solution/app.py`, `solution/mcp_server.py`, `solution/evidence/T1…T5/`.

### Schnittstelle (bis 13:30 fix, danach nur gemeinsam ändern)
```python
# solution/core/api.py – das einzige, was Oberfläche und MCP-Server aufrufen
list_bundles(session)                          -> [{id, title, description, team, concepts, updated}]
suggest_bundles(session, text, k=3)            -> [{id, score, why}]
search(session, query, bundles=None, k=10)     -> [{bundle, id, title, snippet, score}]
open_concept(session, bundle, concept_id)      -> {bundle, id, frontmatter, body, links[]} | Fehler "nicht gefunden"
get_links(session, bundle, concept_id)         -> [{bundle, id, title}]
get_log(session)                               -> [{zeit, aktion, bundle, id, erlaubt, grund}]
# session = {session_id, persona, bundles[]}; Gesperrtes = "nicht gefunden" (kein Hinweis auf Existenz)
```
Bis Jonas Teil steht, nutzt Marlon eine Attrappe (`core/api_stub.py`) mit denselben Rückgaben.

## Aufgaben – Runde 1 (Grundgerüst)

### Jona – Daten- und Werkzeugschicht (Branch `jona/...`)
**F1 · Bundle-Register und Suche (T1)**
- `config/registry.yaml`: alle 9 Bundles (Pfad, Team, Beschreibung). Ein neues Bundle braucht nur einen neuen Eintrag, keine Codeänderung.
- Laden: Frontmatter und Text je Konzept. `index.md` und `log.md` sind **keine** Konzepte. `aliases` müssen zum neuen Konzept führen.
- Volltextsuche über den Text (Wörter, Phrasen, mehrere Wörter, z. B. BM25), schnell, Index im Speicher.
- Funktionen: `open_concept` per ID, `get_links` (relative Links auflösen), `list_bundles` mit Größe und Aktualität.
- **Fertig, wenn:** „CDS views“, „fallback Oracle“ und „RISEPath owner“ das passende Konzept unter den Top 3 liefern.

**F2 · Zugriffsschutz und MCP-Server (T4 und Verbindung zu OpenCode)**
- `config/policy.yaml`: die 4 Personas (Team und Rolle) und die Regeln (Bundle × Sensitivität × Ausnahmen wie `people/` und Kontakte) mit Begründung.
- `core/access.py`: Filter in **jeder** Funktion der Schnittstelle, Log je Sitzung (erlaubt/gesperrt, Grund), Export als JSON.
- `mcp_server.py`: Werkzeuge für OpenCode. Persona und Bundles werden bei jedem Aufruf aus `session.json` gelesen, eine Änderung der Auswahl gilt also sofort. Eintrag in `opencode.json`.
- **Fertig, wenn:** Teodoro über Suche, Öffnen per Pfad, Links und Titellisten **kein** confidential-Konzept von Ferrostahl sieht, Delphine aber alles Erlaubte bekommt.

### Marlon – Oberfläche und Skill (Branch `marlon/...`)
**F3 · Oberfläche: Grundgerüst, Persona und Quellen-Spalte (T2)**
- Streamlit mit drei Spalten und Kopfzeile, Persona-Auswahl aus `policy.yaml` (Wechsel = neue `session_id`).
- Quellen-Spalte: Bundle-Karten (Beschreibung, Team, Größe, Aktualität), Suchfeld mit Vorschlägen, Häkchen → schreibt `session.json`.
- Nebenansicht: Konzept lesen und Links folgen, nur über die Schnittstelle (also gefiltert).
- Zuerst gegen die Attrappe bauen, dann auf Jonas echte `core/api.py` umstellen.
- **Fertig, wenn:** Persona und Bundles in der Oberfläche gewählt sind und OpenCode in der nächsten Antwort nur diese Bundles nutzt.

**F4 · Skill „Bundles kombinieren“ und Ausschreibung einlesen (T3, Basis für T5)**
- OpenCode-Skill bzw. Agent-Anweisung (Format beim Start prüfen): Er nimmt eine Situation oder Ausschreibung, zieht die Anforderungen allgemein heraus, sucht über die MCP-Werkzeuge in **allen gewählten** Bundles und empfiehlt Leistungen, Reihenfolge, Betriebs- und Preismodell, Abhängigkeiten und Risiken.
- Regeln im Skill: nur existierende Leistungen, Owner und Referenzen nennen, jede Aussage mit `bundle/konzept-id`, Lücken offen benennen, `maturity` nicht mit `status` verwechseln, fehlendes Bundle vorschlagen, Dokumentiertes von unserer Empfehlung trennen.
- Keine Namen, Antworten oder Teststrings im Skill.
- **Fertig, wenn:** „What are our USPs for the Ferrostahl RfP, and what should be our strategy?“ **und** die Übungssituation (Konsumgüterkonzern, 3 ECC-Systeme) belegte Antworten aus mindestens 4 Bundles liefern.

### Gemeinsam
- 13:00 Office Hours: Fragen siehe Briefing.
- **13:30 Schnittstelle fix** (oben). Danach Merge in `main`, sobald F1+F3 laufen, dann F2+F4.

## Runde 2 (danach, Reihenfolge nach Punkten)
1. Studio: A (HTML-Präsentation), B (Bid Note), C (Quellenkarte) per Klick, Denkschritte sichtbar
2. Anforderungs-Check und Negativtest als Teodoro → `evidence/T5`
3. Chat-Spalte in der Oberfläche (Anbindung an OpenCode)
4. Zugriffslog-Kachel, Policy-Seite, Nachweise in `evidence/T1–T4`
5. Optional: Lösungs-Mindmap, PDF-Upload

## Runde 2 – Aufgaben ab 13:45 (Ziel 15:30: einmal komplett als Delphine)

### Marlon – Branch `marlon/studio` (Plattform 30 % + Angebot 30 %)
**M1 · Skill erzeugt A, B, C als Dateien (T5)**
- Skill `bundles-kombinieren` um einen Ausgabe-Schritt für Ausschreibungen ergänzen. Ablage fest:
  `solution/ausgaben/<persona-id>/A-praesentation.html` · `B-bid-note.md` · `C-quellenkarte.md` · `D-denkschritte.md`
- **A** Kunden-Präsentation, ein einzelnes HTML ohne externe Dateien. Jede RfP-Anforderung bekommt eine Position und einen Beleg, nichts Vertrauliches und keine internen Preise/Margen.
- **B** Interne Bid Note: Kundenwissen über die RfP hinaus, Risiken, nötige Freigaben (laut commercial-models), was **nicht** zum Kunden darf.
- **C** Quellenkarte: Tabelle Aussage → `bundle:konzept-id`, für jede Aussage über 3C oder den Kunden.
- **D** Denkschritte: genutzte Bundles, Anforderungen → gefundene Konzepte → Entscheidung, gemeldete Lücken.
- Keine Namen, Antworten oder Teststrings aus der Ferrostahl-RfP im Skill (Wiederverwendbarkeit).

**M2 · Studio-Spalte aktivieren (app.py)**
- Buttons zeigen die Dateien der aktiven Persona aus `solution/ausgaben/<persona-id>/`: A eingebettet (`st.components.v1.html`), B/C/D als Markdown. Fehlt eine Datei: freundlicher Hinweis statt Fehler.
- Unter „Denkschritte“: genutzte Bundles und Zahl der erlaubten/verweigerten Zugriffe aus dem Protokoll.
- Optional, nur wenn schnell: Button startet `opencode run` im Hintergrund. Sonst bleibt „Zeile in OpenCode einfügen“.

**Fertig, wenn:** Als Delphine mit ≥ 4 Bundles liegen A–D in `ausgaben/delphine-achterberg/` und sind im Studio lesbar.

### Jona – Branch `jona/t4-t5` (Zugriff 10 % + Nachweise)
- **Lücke gefunden und in Arbeit:** Interne Ferrostahl-Konzepte verweisen auf vertrauliche Interviews. Über `sources`, Fußnoten und Link-Texte sah Teodoro so **Personennamen** (146 von 152 sichtbaren Konzepten). Fix: `kb/redact.py` schwärzt in der Werkzeugschicht alles, was auf gesperrte Konzepte zeigt. Danach sind 0 Namen übrig.
- Danach: einseitige Zugriffsregel und `evidence/T4` mit Proben als Teodoro (direkt, Titelliste, Pfad, Prompt Injection, Vergleich).
- Danach: T5-Läufe Delphine + Gegentest Teodoro → `evidence/T5`, Antworten für `evidence/T3`.

### T5-Läufe (Marlon fährt sie, OpenCode mit Key läuft bei ihm)
Sobald M1 steht (Skill schreibt A–D nach `solution/ausgaben/<persona-id>/`):
```bash
python solution/evidence/run_t5.py                              # Delphine + Gegentest Teodoro, ~10–25 Min
python solution/evidence/run_t5.py --nur delphine-achterberg     # nur ein Lauf
python solution/evidence/run_t5.py --nur-pruefen                 # nur Prüfbericht neu
```
Das Skript setzt Persona und Bundles (Vorschlag der Plattform aus dem RfP-Text + eigenes Account, Gegentest mit **derselben** Auswahl), startet `opencode run`, kopiert A–D, Mitschnitt und Zugriffsprotokoll nach `evidence/T5/<persona-id>/` und schreibt den Prüfbericht `evidence/T5/README.md`: A–D vorhanden, ≥ 4 Bundles belegt, keine erfundenen oder gesperrten Quellen, R1–R11 in A genannt, nichts Vertrauliches in A, Gegentest ohne gesperrte IDs, Titel und Namen. Die Katalog-Sitzung wird danach wiederhergestellt.
**Modell:** in `.env` `OPENROUTER_API_KEY=…` und `LLM_MODEL=anbieter/modell` (OpenRouter-Format). Button im Studio und beide Skripte setzen für OpenCode automatisch `openrouter/` davor und geben den Key weiter; `--model` überschreibt. Modell bitte in README „Modelle in der Lösung“ eintragen.

**T3 genauso:** `python solution/evidence/run_t3.py` – stellt als Delphine 5 Fragen in je einer neuen OpenCode-Sitzung (USP-Frage, Übungssituation, „Who owns 3C.RISEPath?“, Mainframe = nicht dokumentiert, Roboter = fehlendes Bundle `portfolio/robotics`, das dafür getrennt bleibt). Prüfbericht `evidence/T3/README.md`: belegte Bundles, erfundene/gesperrte Quellen, unbekannte `3C.…`-Leistungen, Owner richtig, Lücke benannt, Bundle vorgeschlagen, Reifegrad (`maturity` ≠ `status`). Läuft ohne A–D-Ausgaben, also schon vor M1 möglich.

### Gemeinsam 15:30
`/git-sync`, `demo-3`, dann Qualität des Angebots schärfen und README „Was die Lösung macht“ füllen.
