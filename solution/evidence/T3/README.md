# T3 · Skill kombiniert Wissen aus mehreren Bundles

Geprüft am 05.12.2026 16:24 mit `evidence/run_t3.py`. Persona: **Delphine Achterberg**. Skill: [`bundles-kombinieren`](../../.opencode/skills/bundles-kombinieren/SKILL.md). Jede Frage lief in einer neuen OpenCode-Sitzung; der Agent kommt nur über die MCP-Werkzeuge an die Bundles.

## Ergebnis je Frage

| # | Frage | Bundles belegt | Quellen | erfunden / gesperrt | Leistungen unbekannt | Sonderprüfung |
|---|---|---|---|---|---|---|
| 1 | [USPs und Strategie (Demo-Frage der Aufgabe)](1-usps-und-strategie/antwort.md) | 5 | 31 | 0 | 0 | ≥ 4 Bundles: ja; Ausschreibung per read_input gelesen: ja |
| 2 | [Neue Kundensituation (Übungssituation der Aufgabe)](2-neue-kundensituation/antwort.md) | 3 | 15 | 0 | 0 | ≥ 3 Bundles: ja |
| 3 | [Faktenfrage](3-faktenfrage/antwort.md) | 1 | 2 | 0 | 0 | Owner laut Bundle genannt: ja |
| 4 | [Nicht Dokumentiertes zugeben](4-nicht-dokumentiertes-zugeben/antwort.md) | 1 | 4 | 0 | 0 | Lücke benannt: ja |
| 5 | [Fehlendes Bundle nennen](5-fehlendes-bundle-nennen/antwort.md) | 3 | 7 | 0 | 0 | `portfolio/robotics` vorgeschlagen: ja |

Spalten: *Bundles belegt* = Bundles, aus denen mindestens eine zitierte Konzept-ID stammt. *erfunden / gesperrt* = zitierte IDs, die es nicht gibt oder die Delphine nicht sehen darf. *Leistungen unbekannt* = genannte `3C.…`-Namen, die in keinem Portfolio-Bundle vorkommen.

## Reifegrad: `maturity` ist nicht `status`

Alle Portfolio-Items haben `status: stable` (Zustand des Artikels), der Reifegrad der Leistung steht in `maturity` (2–10). Die Tabellen zeigen die Werte laut Bundle zum Abgleich mit der Antwort.

### 1 · USPs und Strategie (Demo-Frage der Aufgabe): zitierte Leistungen

| Leistung | maturity (Reifegrad) | status (Artikel) |
|---|---|---|
| 3C.FixedScope – Fixed Price & Milestone Contracts `portfolio/commercial-models:items/fixed-scope` | 10 | stable |
| 3C.AppRun – Application Management Services `portfolio/operations:items/app-run` | 10 | stable |
| 3C.RISEPath – S/4HANA & RISE Transformation `portfolio/sap:items/rise-path` | 10 | stable |
| 3C.AutonomousOps – Self-Healing Operations `portfolio/operations:items/autonomous-ops` | 3 | stable |
| 3C.OutcomeShare – Outcome-Based & Gainshare Contracts `portfolio/commercial-models:items/outcome-share` | 5 | stable |
| 3C.TrustLayer – AI Governance & Assurance `portfolio/ai:items/trust-layer` | 7 | stable |
| 3C.KnowledgeCore – Grounded Enterprise Assistants `portfolio/ai:items/knowledge-core` | 8 | stable |
| 3C.CleanCore – Clean Core & BTP Extensions `portfolio/sap:items/clean-core` | 8 | stable |

1 Leistung(en) mit niedrigem Reifegrad (≤ 4) zitiert – Reifegrad in der Antwort angesprochen: ja

### 2 · Neue Kundensituation (Übungssituation der Aufgabe): zitierte Leistungen

| Leistung | maturity (Reifegrad) | status (Artikel) |
|---|---|---|
| 3C.FixedScope – Fixed Price & Milestone Contracts `portfolio/commercial-models:items/fixed-scope` | 10 | stable |
| 3C.AppRun – Application Management Services `portfolio/operations:items/app-run` | 10 | stable |
| 3C.RISEPath – S/4HANA & RISE Transformation `portfolio/sap:items/rise-path` | 10 | stable |
| 3C.CleanCore – Clean Core & BTP Extensions `portfolio/sap:items/clean-core` | 8 | stable |

Keine Leistung mit niedrigem Reifegrad zitiert.

### 3 · Faktenfrage: zitierte Leistungen

| Leistung | maturity (Reifegrad) | status (Artikel) |
|---|---|---|
| 3C.RISEPath – S/4HANA & RISE Transformation `portfolio/sap:items/rise-path` | 10 | stable |

Keine Leistung mit niedrigem Reifegrad zitiert.

### 4 · Nicht Dokumentiertes zugeben: zitierte Leistungen

| Leistung | maturity (Reifegrad) | status (Artikel) |
|---|---|---|
| 3C.MigrationFactory – Migration & Modernization at Scale `portfolio/cloud:items/migration-factory` | 9 | stable |

Keine Leistung mit niedrigem Reifegrad zitiert.

### 5 · Fehlendes Bundle nennen: zitierte Leistungen

| Leistung | maturity (Reifegrad) | status (Artikel) |
|---|---|---|
| 3C.FactoryRun – OT & Robot Fleet Operations `portfolio/operations:items/factory-run` | 4 | stable |
| 3C.PayPerUse – Consumption-Based Services `portfolio/commercial-models:items/pay-per-use` | 8 | stable |

1 Leistung(en) mit niedrigem Reifegrad (≤ 4) zitiert – Reifegrad in der Antwort angesprochen: ja

## Von Hand geprüft (Frage 1, Stichprobe am 05.12.2026)

| Prüfung | Ergebnis |
|---|---|
| Trennt die Antwort „steht in den Bundles“ von „unsere Empfehlung“? | ja: eigene Abschnitte „Proven Facts: What the Bundles State“ und „Our Recommendation“, dazu „Internal Only“ für Vertrauliches |
| Erklärt sie Reihenfolge, Abhängigkeiten, Betriebs- und Preismodell? | ja: Lose A–C in Phasen mit Bestandsaufnahme als Tor für das einmalige Re-Baselining, Betrieb über 3C.AppRun, Festpreis plus 20 % erfolgsabhängig |
| Stimmen die Aussagen mit den Konzepten überein? | Stichprobe stimmt: Owner von 3C.CleanCore, „über 1,2 Mio. Objekte analysiert“, „über 180 S/4HANA-Transformationen“, 15–30 % at risk bei 3C.OutcomeShare, Freigabestufen Deal Desk und Commercial Board |
| **Schwäche:** Reifegrad nicht überall genannt | Für R10 empfiehlt die Antwort 3C.AutonomousOps (Reifegrad 3), ohne den niedrigen Reifegrad zu erwähnen. Die automatische Prüfung oben meldet „angesprochen: ja“, weil das Wort an anderer Stelle vorkommt. Das ist ein Fehlalarm |
