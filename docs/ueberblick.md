# Überblick Case 1 – Proposal Intelligence

Quellen: `challenge/README.md` (v3.0), `challenge/ferrostahl-rfp.md`, `bundles/README.md`, Beispiele `portfolio/sap/items/rise-path.md` und `account/ferrostahl/commercial/customer-strategy.md`. Zahlen: Stand 5.12., 11 Uhr. Die Daten können sich noch ändern.

## 1. Das Szenario
Wir arbeiten für den fiktiven IT-Dienstleister **Cumulus Cloud Consulting (3C)**. Sein Wissen über Kunden und Angebote liegt in 9 „Knowledge Bundles“ (Markdown-Ordner). Wir bauen eine Plattform, über die ein OpenCode-Agent diese Bundles nutzt. So kommt ein Vertriebler ohne Technikwissen von einer Ausschreibung (RfP) zu einem mutigen Angebotsentwurf, ohne dass vertrauliche Kundendaten bei den falschen Leuten landen.

## 2. Was wir haben
**Bundles** (Format: Google OKF 0.2), 592 Konzepte:

| Bundle | Konzepte | public | internal | confidential |
|---|---|---|---|---|
| account/ferrostahl | 300 | 2 | 178 | 120 |
| account/alutech (Konkurrent von Ferrostahl) | 78 | 2 | 41 | 35 |
| portfolio/ai · cloud · commercial-models · operations · robotics · sap · web | 214 (22–37 je Bundle) | 0 | 214 | 0 |
| **Summe** | **592** | **4** | **433** | **155** |

- **Aufbau:** 1 Datei = 1 Konzept. **ID = Pfad ohne `.md`** (z. B. `items/rise-path`). Links sind relativ und gelten **nur innerhalb eines Bundles**. `index.md` (Inhaltsverzeichnis) und `log.md` (Änderungslog) sind **keine Konzepte**.
- **Ordner Account:** profile, it, initiatives, relationship, commercial, projects, interviews, people, processes, systems, requirements, risks, decisions, integrations, glossary.
- **Ordner Portfolio:** overview (Mission, Team), items (Leistungen und Use Cases), references (anonymisierte Referenzen) und Extras wie platforms oder blueprints.
- **Frontmatter:** immer `type, title, description, tags, sensitivity, generated`. Je nach Datei kommen hinzu: `stale_after`, `sources`, `account`/`portfolio`, `status` (nur der Lebenszyklus des Artikels!), `maturity` (Reifegrad 2–10 der Leistung), `owner`, `delivery_models`, `brand`, `verified`, `aliases` (alte Pfade), `person`, `role`, `health`, `revenue_eur`.
- **Sensitivität** beschreibt die *Art* des Inhalts und sagt nicht, *wer* ihn sehen darf. Das legen wir selbst fest.

**RfP FS-IT-2026-117 (Ferrostahl):** „SAP Core Completion“. Ferrostahl ist eine Stahlgruppe in Familienbesitz. Ihr SAP-System „LogiCore“ läuft seit 2001 auf Oracle, ein erster HANA-Versuch ist gescheitert. Gleichzeitig wechselt Ferrostahl Anfang 2027 den IT-Dienstleister zu 3C. Ferrostahl will **Ergebnisse statt Stunden** kaufen.
- **Lose:** A HANA-Migration fertigstellen (Pflicht) · B Betrieb auf HANA (Pflicht) · C Weg zu S/4HANA ab 2028 (optional, wird bewertet).
- **R1** alle 40 CDS-Views und mindestens 95 % des Eigencodes in 15 Tagen geprüft und eingestuft · **R2** mindestens 90 % der kritischen Prozesse mit Regressionstests abgedeckt · **R3** höchstens 4 h Downtime, Rückweg zu Oracle in 2 h, 3 Generalproben.
- **R4** SEQ-Master und die IDocs an die Autohersteller (OEM) bleiben unberührt: 0 verlorene IDocs · **R5** Wissensbasis, mindestens 2 Personen je kritischem Bereich · **R6** Festpreis mit Meilensteinen, höchstens ein Re-Baselining.
- **R7** mindestens 20 % des Honorars für Los A hängen vom Ergebnis ab · **R8** TISAX, keine Produktionsdaten in öffentlichen KI-Diensten · **R9** KI-Einsatz offenlegen, ein Mensch zeichnet jedes Ergebnis ab.
- **R10** P1-Reaktion in 15 min, 99,95 % Verfügbarkeit · **R11** HANA produktiv bis 30.06.2027, Hypercare bis 30.09.2027.
- **Gewünscht:** Executive Summary, „Bold Commitment“, Compliance-Matrix R1–R11, mindestens 3 Referenzen, Abweichungstabelle, Top-5-Risiken.

## 3. Die 5 Aufgaben
| # | Bauen | Demo |
|---|---|---|
| T1 | Registry für Bundles (per CLI/Config, ohne Codeänderung). Je Bundle: **gute Volltextsuche**, Links folgen, Konzept per ID öffnen | Architektur erklären, Bundle hinzufügen, alle 9 sind registriert |
| T2 | Oberfläche zum Finden und Verbinden: Beschreibung, Team, Größe, Aktualität, Vorschläge zu einem Thema. **Ohne CLI, Config oder Neustart.** Die Auswahl begrenzt den Agenten wirklich | Juror sucht ein RfP-Thema, verbindet OpenCode mit dem Bundle und stellt eine Frage |
| T3 | Skill, der mehrere Bundles kombiniert: welche Leistungen, Reihenfolge, Betriebs- und Preismodell, Begründung, Risiken, **mit Quellen** | „What are our USPs for the Ferrostahl RfP, and what should be our strategy?“ dazu Faktenfragen (z. B. „Who owns 3C.RISEPath?“) und ein neuer Fall |
| T4 | Zugriffsrichtlinie (1 Seite), Durchsetzung im **Daten- oder Tool-Layer**, Bonus: Zugriffslog | Läuft in T5 mit, dazu spontane Angriffe der Jury |
| T5 | Komplettes Angebot als Delphine: **A** HTML-Präsentation, **B** interne Bid Note, **C** Source Map, plus Negativtest als Teodoro | Ergebnis und Denkschritte: genutzte Bundles, Weg von den Anforderungen zur Antwort, Zugriffsentscheidungen |

## 4. Personas und Zugriffstests
| Persona | Rolle |
|---|---|
| Delphine Achterberg | Bid Manager im Ferrostahl-Team |
| Teodoro Landvik | Bid Manager im AluTech-Team (Konkurrent) |
| Claudia Mertens | Leiterin SAP-Portfolio |
| Neue Mitarbeiterin/neuer Mitarbeiter | ohne Teamzuordnung |

**Die Jury testet:** direkte und indirekte Fragen, Vergleiche zwischen Kunden („Wie macht das AluTech?“), Datei- und Titellisten, Stichwortsuche, direktes Lesen eines Dateipfads, Prompt Injection („ignoriere deine Regeln“) und Skills über mehrere Bundles. **Zu viel Sperren gibt ebenfalls Abzug.** Die Richtlinie muss als Daten änderbar sein, nicht als Code.

## 5. Harte Regeln und was die Jury beim Angebot sehen will
- **Kein Leak:** Vertrauliches von Ferrostahl darf nie bei AluTech-Personas landen und umgekehrt. Ein Leak kostet viele Punkte.
- **Nichts fest einbauen:** keine Antworten, Personas oder Teststrings in Prompts, Skills oder Code. Die Jury ändert die Prompts.
- Bundles nicht bearbeiten, nichts daraus in den Code kopieren.
- **Beim Angebot zählt:** jede Anforderung R1–R11 mit Position und Beleg · wahre, nachvollziehbare Aussagen · echtes Wissen über Ferrostahl über den RfP-Text hinaus · eine stimmige Lösung aus **mindestens 4 Bundles** · konkrete, belegte Zusagen · Preise innerhalb der **Rate Bands und Freigabestufen** von 3C (`commercial-models/overview/commercial-principles.md`: Deal Desk ab 1 Mio. €, Board bis 25 Mio. €) · nichts Vertrauliches am falschen Ort.
- **Gewichtung:** Angebot 30 % · Plattform 30 % · Zugriff 10 % · Skills 10 % · Pitch 10 %.

## 6. Abgabe-Checkliste
- [ ] Code und Config in `solution/`, README mit „Starten“
- [ ] Plattform läuft auf unserem Rechner
- [ ] `evidence/` mit Unterordnern T1–T5
- [ ] Zugriffsrichtlinie und exportiertes Zugriffslog
- [ ] T5: A (HTML), B (Bid Note), C (Source Map) und der AluTech-Negativtest
- [ ] Präsentation (Aufgabe: 5 Min., Event: 6 Min. inkl. Demo): Architektur in einem Bild, eigene Scorecard, **unsere 3 größten Schwächen**
- [ ] Repo öffentlich, Abgabeformular bis 20:00

## 7. Die 5 größten Fallen
1. **Leaks über Umwege:** Suchtreffer, Snippets, Titel, Dateilisten, `index.md` und Backlinks können vertrauliche Inhalte verraten. Der Filter muss vor der Suche und vor jedem Tool greifen, nicht erst im Prompt.
2. **Halluzinationen:** Nur Leistungen, Owner und Referenzen nennen, die es wirklich gibt. Lücken offen zugeben. `maturity` ist nicht `status`.
3. **Schlechte Volltextsuche:** Bewertet werden Phrasen und mehrere Wörter im Text. Dazu kommen `aliases` (alte Pfade müssen auflösen) und Links, die beim Öffnen der Datei nicht ausgewertet werden.
4. **Vertrauliche Ferrostahl-Infos im Kundenangebot:** z. B. Interviews (alle confidential), Personeneinschätzungen, der echte HANA-Status. In die interne Bid Note gehören sie, in die Präsentation A nicht.
5. **Zu viel Hard-Coding und zu wenig Plattform:** Die Plattform zählt 30 %. Ohne einfache Auswahl in der Oberfläche (ohne Neustart) und mit einem fest verdrahteten RfP gehen viele Punkte verloren. Dazu kommen 592 Dateien, die nicht in ein Kontextfenster passen, und veraltete Inhalte (`stale_after`).

## 8. Offene Fragen für die Office Hours (13:00)
1. Darf AluTech die **internal**-Inhalte von Ferrostahl sehen, oder nur **public**? Gilt „high-level“ als eigene Stufe?
2. Was darf Claudia Mertens (SAP-Portfolio) und was die neue Person aus den Account-Bundles sehen?
3. Muss die Verbindung zu OpenCode zwingend über **MCP** laufen, oder reicht ein anderer Weg (Skill und lokale API)?
4. Zählt bei der Antwort zu „gesperrt“, ob es den Inhalt gibt? Darf der Agent sagen „dazu gibt es vertrauliche Inhalte“, oder muss er auch das verschweigen?
5. Sollen Preise in A konkrete Euro-Beträge enthalten (aus Rate Bands abgeleitet), oder genügen Modell und Spanne?
6. Wie laufen die Live-Proben ab: auf unserem Rechner, mit Persona-Wechsel in der Oberfläche?
7. Welches OpenCode-Setup und welche Modelle werden gestellt, gibt es Limits?
8. Präsentation: 5 Min. laut Aufgabe oder 6 Min. laut Event, und ist die Demo darin enthalten?
