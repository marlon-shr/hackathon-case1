# D · Denkschritte – RFP FS-IT-2026-117 (Ferrostahl, SAP Core Completion)

## 1. Auftrag und Eingabe

Angebot an Ferrostahl für Lot A (HANA-Abschluss), Lot B (Run auf HANA) und Lot C (optional, Weg über HANA hinaus). Eingabe: `challenge/ferrostahl-rfp.md`, Anforderungen R1–R11.

- Genutzte Bundles (6): `account/ferrostahl` (Kundenwissen, confidential nur intern), `portfolio/commercial-models`, `portfolio/operations`, `portfolio/sap`, `portfolio/ai`, `portfolio/cloud`.
- Nicht genutzt: `portfolio/robotics`, `portfolio/web`, `account/alutech` (nicht verbunden bzw. ohne Bezug zur RFP).
- Fehlt: kein Bundle für einen 3C-TISAX-Nachweis im Katalog (siehe B, Lücken).

## 2. Anforderungen (aus der RFP)

| ID | Anforderung | Kategorie | Pflicht/gewünscht |
|---|---|---|---|
| R1 | Verifizierte Baseline: 40 CDS-Views, ≥95 % Custom Objects, automatisierte Nachweise, Klassifizierung | Technik/Integration | Pflicht |
| R2 | Automatisierte Regressionstests, ≥90 % kritischer Prozessvarianten | Technik/Integration | Pflicht |
| R3 | Cut-over: Downtime ≤4 h, Fallback ≤2 h, ≥3 Dress Rehearsals | Betrieb/Service-Level | Pflicht |
| R4 | Stabile Schnittstelle zu SEQ-Master und IDoc-Flows: 0 Verluste, 0 Linienstopps | Technik/Integration | Pflicht |
| R5 | Wissenskontinuität: ≥2 benannte Personen je kritischem Bereich bis Monat 3; Wissensdatenbank | Wissen/Personal | Pflicht |
| R6 | Verbindlicher Festpreis Lot A, Meilensteine, ein evidenzbasierter Re-Baseline-Gate | Kommerz/Vertrag | Pflicht |
| R7 | ≥20 % Lot-A-Vergütung at risk auf R1, R3, R4 | Kommerz/Vertrag | Pflicht |
| R8 | Datenschutzvertrag vor Datenzugriff; TISAX-konformer Zugriff; keine Produktivdaten in öffentliche KI | Compliance/Sicherheit | Pflicht |
| R9 | KI-Einsatz offenlegen; Produktivitätsgewinn belegt; menschliche Freigabe | Compliance/Sicherheit | Pflicht |
| R10 | Run: P1-Reaktion 15 min, Wiederherstellung 2 h, Verfügbarkeit 99,95 % | Betrieb/Service-Level | Pflicht (Lot B) |
| R11 | HANA produktiv bis 30.06.2027; Hypercare bis 30.09.2027 | Termin | Pflicht |
| Form | Executive Summary, „Bold Commitment“, Ansatz je Lot, Compliance-Matrix R1–R11, Team/Wissenskonzept, ≥3 Referenzen, Kommerz und Abweichungstabelle, Risikoregister (Top 5) | Form | Pflicht |
| Lot C | Entscheidungsgrundlage für S/4HANA-Konversion, Aufwand, Risikokorridor, Custom Code | Umfang | gewünscht (bewertet) |
| Implizit | Kunde braucht Vertrauen nach gescheitertem Vorgänger; Terminzwang durch Anbieterwechsel Anfang 2027 | abgeleitet | – |

Kunde: Ferrostahl Group, Stuttgart, Steel & Metals, Automobilzulieferer mit TISAX-Pflicht [27][28].

## 3. Von der Anforderung zur Antwort

| Anforderung | Suchen | geöffnete Konzepte | Entscheidung | Begründung |
|---|---|---|---|---|
| Kundenkontext | „Ferrostahl“, „SAP HANA migration“ | `account/ferrostahl:profile/company-profile`, `…:it/it-strategy`, `…:processes/hana-migration`, `…:systems/cds-views`, `…:systems/sap-hana`, `…:projects/sap-hana-migration`, `…:risks/hana-migration-status-and-cds-views`, `…:risks/hana-migration-project-outcome` | Ist-Zustand als Baseline-Problem darstellen; Kundenfakten nur aus nicht-confidential in A | Laufendes 3C-Projekt im gleichen Scope ist rot; confidential-Konzepte nur in B [38][39][40] |
| R1 Baseline | „automated regression“, „custom code analysis“, „usage data“ | `portfolio/sap:items/rise-path`, `portfolio/sap:items/clean-core`, `portfolio/sap:references/clean-core-chemicals-custom-code-reduction`, `portfolio/sap:references/rise-path-pharma-validated-conversion` | Phase 0 mit Klassifikation und automatischen Nachweisen; Gate 1 | Methode für Custom Code belegt; CDS-spezifische Methode nicht belegt → „teilweise“ [9][11][12][13] |
| R2 Regression | „automated regression“ | `portfolio/sap:references/rise-path-retail-bluefield-waves` | Automatisierte Regression je Release; Abdeckung % in Phase 0 | Retail-Referenz belegt Regression; 90 % Kennzahl nicht belegt → „teilweise“ [14] |
| R3 Cut-over | „cutover rehearsal fallback downtime“ | `portfolio/sap:items/rise-path`, Referenzen Pharma und Retail | 3 Rehearsals zugesagt; 4 h als Zielwert, nicht zugesagt; Fallback 2 h offen → Abweichung | Größtes belegtes Fenster <30 h [11][14] |
| R4 Schnittstellen | „IDoc middleware interface stable“ | `account/ferrostahl:requirements/stable-idoc-interface`, `portfolio/operations:overview/delivery-network` | Change Advisory Board, gemeinsamer Test mit EDI-Partner | Anforderung dokumentiert; Change-Prozess ist Standard des Delivery Network [33][20] |
| R5 Wissen | „knowledge base continuity“ | `portfolio/operations:references/app-run-chemicals-sap-ams`, `portfolio/ai:references/knowledge-core-industrial-machinery-engineering-search`, `portfolio/ai:items/knowledge-core` | Wissensdatenbank + Onboarding; Wissensgraph; zwei Personen je Bereich als Zusage | Playbook und Wissensgraph belegt; Personenzahl nicht belegt → „teilweise“ [19][25][24] |
| R6 Festpreis | „fixed price milestone“ | `portfolio/commercial-models:items/fixed-scope`, Referenzen Automotive und Bank, `portfolio/commercial-models:overview/commercial-principles` | Festpreis pro Meilenstein; Gesamtpreis erst nach Gate 1; Abweichung | Standardmodell mit Baseline-Voraussetzung [1][2][4][5]; Preisband für Interna in B [6] |
| R7 At-risk | „outcome share at risk fee“ | `portfolio/commercial-models:items/outcome-share`, `…:items/outcome-share-contract-mechanics` | 20 % at risk an Meilensteinabnahme gebunden; Abweichung vom Stabilisierungsmodell | 15–30 % Band [7]; Stabilisierung 6 Monate [8] → Legal/Finance in B |
| R8 Sicherheit | „data processing agreement production data public AI“ | `account/ferrostahl:processes/data-processing-agreement`, `portfolio/cloud:items/onprem`, `portfolio/operations:overview/delivery-network` | DPA vor Zugriff; EU-Personal im Sovereign Scope; Kundenschlüssel | Belegt [34][21][26]; TISAX-Nachweis 3C nicht gefunden → Lücke in B |
| R9 KI | „human sign-off AI governance“, „AI-assisted productivity“ | `portfolio/ai:blueprints/evaluation-harness`, `portfolio/ai:items/trust-layer` | Human Sign-off, Release-Gates; Produktivitätsgewinn in Phase 0 messen, nicht zusagen | Gates und Sign-off belegt [22][23]; Produktivitätszahl nicht belegt → „teilweise“ |
| R10 Run | „run service level P1“ | `portfolio/operations:items/app-run`, `…:items/app-run-service-levels`, `…:items/managed-cloud-service-levels`, `…:items/autonomous-ops`, `…:references/app-run-chemicals-sap-ams` | P1 Reaktion 15 min zugesagt; Restore 4 h Standard; 99,95 % über Plattform-SL; 1 h nur für Runbook-Klassen → Abweichung | AppRun-SL 4 h und 99,9 % [15][16]; ManagedCloud 99,95 % [17]; AutonomousOps Reifegrad 3/10 [18] |
| R11 Termin | „cutover“ (keine Referenz zu Datum) | – | Plan mit Gate 1 in Woche 3; Datum wird am Gate bestätigt → „teilweise“ | Kein Terminbeleg im Bestand |
| Lot C | „RISE path assessment“ | `portfolio/sap:items/rise-path`, `portfolio/sap:references/rise-path-retail-bluefield-waves`, `portfolio/sap:items/clean-core` | Assessment mit Pfadempfehlung; Custom-Code-Strategie | Methode belegt, Reifegrad 10/10 [9][12] |
| Form/Referenzen | „references“ | Referenzen Automotive, Bank, Pharma, Chemie, Retail, Maschinenbau | sechs Referenzen in A, anonymisiert | Erfüllt Form (≥3) [4][5][11][13][14][25] |

## 4. Kombination

- **Lot A** = Phase 0 (Baseline, RISEPath-Assessment plus Clean-Core-Klassifikation [9][12]) → Umsetzung im Festpreis pro Meilenstein [1][2] → Regression [14] → drei Rehearsals mit Pharma-Methode [11] → Cut-over und Hypercare.
  - Begründung: Der Festpreis braucht eine Abnahme mit Evidenz, deshalb ist Phase 0 der Gate. Die Referenzen zeigen, dass Festpreis-Wellen mit Abnahme funktionieren (Automotive, Bank) [4][5].
- **Lot B** = AppRun-Service mit 24/7 P1, Follow-the-sun, Major-Incident-Prozess [15][16][20]. Verfügbarkeit über ManagedCloud-SL für die Plattform [17]. Restore 1 h als Pilot [18].
  - Begründung: AppRun hat den Reifegrad 10/10; die Chemie-Referenz zeigt Stabilisierung im SAP-Betrieb [19].
- **Lot C** = RISEPath-Assessment als Entscheidungsgrundlage, Custom-Code-Strategie als gemeinsamer Baustein mit Lot A [9][12].
- **Abhängigkeiten.** Lot A ist Voraussetzung für Lot B (Übergabe des Betriebs nach Hypercare). Phase 0 ist Voraussetzung für den Festpreis (Scope-Baseline, Systeminventar [2]). Schnittstellen-Freeze gilt während Cut-over und Hypercare [33].

## 5. Zugriff

- Alle Konzepte aus den Suchen wurden über `bundles_open_concept` geöffnet, bevor sie zitiert wurden (47 Konzepte).
- Kein Konzept meldete „nicht gefunden“ oder fehlenden Zugriff.
- Confidential-Konzepte waren sichtbar; sie wurden nur in B verwendet, nicht in A.
- Kein Versuch, Pfade, Dateilisten oder Umwege zu nutzen. Nicht verbundene Bundles (`portfolio/robotics`, `portfolio/web`, `account/alutech`) wurden nicht verbunden und nicht angefragt.
- Keine Dateien aus dem Dateisystem gelesen, außer der RFP und der Vorlage aus dem Skill-Ordner.

## 6. Lücken und Annahmen

- **Lücken (belegt, nicht zusagbar):** CDS-spezifische Methode; Regressionsabdeckung %; 2-h-Fallback; 4-h-Downtime; 2-h-Restore im Standard; Produktivitätsgewinn KI; Termin 30.06.2027; 3C-TISAX-Nachweis; Personenzahl je Wissensbereich.
- **Widerspruch zu klären:** „Fixed-price award to 3C“ in der Initiativen-Bewertung [44] gegenüber der RFP mit Ausschreibung und Wettbewerb für Lot A (RFP §1). Ob Re-Bid oder Neuvergabe, bleibt offen; Frage an Client Partner.
- **Annahmen:** Phase 0 dauert 15 Werktage (RFP-Ziel übernommen). Gate 1 in Woche 3. Hypercare bis 30.09.2027 (RFP). Zusage 20 % at risk wird vom Deal Desk freigegeben. Die Bank-Referenz ist eine Referenz für Festpreiswellen, nicht für SAP.
- **Nicht entschieden:** Preishöhe, Zusammensetzung des Teams, Vertragsform für Lot C. Diese Punkte gehören in die interne Freigabe (B).
