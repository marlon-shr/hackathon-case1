# Quellenkarte – FS-IT-2026-117 (Ferrostahl, SAP Core Completion)

NUR INTERN. Jede Aussage über 3C, den Kunden oder Leistungen in A und B hat hier eine Nummer. Beleg = geöffnetes Konzept (`bundle:pfad`).

| Nr | Aussage | Beleg (bundle:pfad) | Feld/Abschnitt | sensitivity | verwendet in |
|---|---|---|---|---|---|
| 1 | LogiCore ist das SAP-ERP von Ferrostahl (Order-to-Cash, Beschaffung, MRP, Finanzen); DEV/QAS/PRD; Oracle-DB darunter | `account/ferrostahl:systems/sap-erp` | Overview, System Landscape | internal | A, B |
| 2 | HANA-Migration ist nicht abgeschlossen; Oracle fährt Nachtbatch und Tagesproduktion | `account/ferrostahl:systems/sap-hana` | Overview | internal | A, B |
| 3 | Oracle-DB 3,8 TB, Primär/Standby; Undo-Tablespace manuell auf 120 GB wegen ORA-01555 | `account/ferrostahl:systems/oracle-database` | Technical Facts | internal | B |
| 4 | Initiative HANA-Migration: Scope CDS-Views, Test-/QAS-Systeme, Fiori, Cut-over-Planung; Zeitraum 2026-10 bis 2027-09; in Arbeit | `account/ferrostahl:initiatives/initiatives` | Current Initiatives | internal | A, B |
| 5 | CDS-Views wurden von einem externen Berater entwickelt; Status wird im Projekt bewertet | `account/ferrostahl:systems/cds-views` | Overview | internal | A, B |
| 6 | Dokumentation muss den tatsächlichen Stand inkl. aller CDS-Views und informeller Workflows abbilden | `account/ferrostahl:requirements/complete-and-accurate-documentation` | Requirement, Acceptance Idea | internal | A, B |
| 7 | Separate HANA-Testinstanz mit 512 GB RAM | `account/ferrostahl:systems/hana-test-instance` | Technical Facts | internal | B |
| 8 | Fiori-Apps für Key-User sind auf den CDS-Views geplant | `account/ferrostahl:systems/sap-hana` | Migration Work | internal | A |
| 9 | SEQ-Master: Delphi/Btrieve, Datenaustausch per Flatfile; Modernisierung vorgeschlagen mit REST, API-Gateway, Logging | `account/ferrostahl:requirements/seq-master-modernization` | Overview, Interface Modernization | internal | A, B |
| 10 | Produktionslinie läuft durchgehend; SEQ-Master darf nicht abgeschaltet werden, Modernisierung nur im Livebetrieb | `account/ferrostahl:requirements/24-7-production-uptime` | Requirement, Implications | internal | A, B |
| 11 | SEQ-Master-Server muss vor dem finalen Cut-over virtualisiert werden | `account/ferrostahl:requirements/seq-master-virtualization-before-cut-over` | Requirement | internal | A, B |
| 12 | SEQ-Master-Wissen muss übergeben sein, bevor der Vertrag des externen Betreuers endet | `account/ferrostahl:requirements/seq-master-knowledge-continuity` | Requirement, Acceptance Criteria | internal | A, B |
| 13 | Erfolgskriterien Übergang: kein Produktionsausfall, strikte Budgeteinhaltung, termingerechter Cut-over | `account/ferrostahl:requirements/transition-success-criteria` | Criteria | internal | A, B |
| 14 | Stabile IT-Grundlage ohne Experimente und ohne vermeidbares Risiko (Geschäftsführung) | `account/ferrostahl:requirements/stability-requirement` | Requirement | internal | A, B |
| 15 | Key-User und Tagesbetreiber müssen in Entscheidungen zu den Systemen eingebunden werden | `account/ferrostahl:requirements/key-user-involvement` | Requirement | internal | A, B |
| 16 | Auftragsverarbeitungsvertrag (Art. 28 DSGVO) muss vor dem ersten Datenzugriff durch 3C unterzeichnet sein | `account/ferrostahl:processes/data-processing-agreement` | Requirement, Steps | internal | A, B |
| 17 | Re-Tender-Bewertung nach gewichteten Kriterien: Preis, Qualität, Referenzen, Personal | `account/ferrostahl:processes/it-re-tendering` | Description | internal | B |
| 18 | 3C betreut Ferrostahl seit 2026 (Re-Tender-Gewinn); Kooperation umfasst SAP-Transition und Betrieb; Cut-over geplant Anfang 2027 | `account/ferrostahl:relationship/relationship-history` | Overview | internal | A, B |
| 19 | IT-Strategie: stabiler Kernbetrieb, geordnete Übergabe mit vollständigem Wissenstransfer, HANA, SEQ-Master-Modernisierung, TISAX/DSGVO | `account/ferrostahl:it/it-strategy` | Themes | internal | A, B |
| 20 | Initiative Netzsegmentierung und TISAX-Readiness, Zeitraum 2026-10 bis 2027-12, Status Planung | `account/ferrostahl:initiatives/initiatives` | Current Initiatives | internal | B |
| 21 | 3C.RISEPath, Reifegrad 10/10, Owner Emeka Oyelaran; Bluefield/Brownfield/Greenfield; Readiness-Assessment inkl. Custom-Code-Analyse; Cut-over mit Downtime im Bereich eines Wochenendes; über 180 S/4HANA-Transformationen | `portfolio/sap:items/rise-path` | Summary, Differentiators, Maturity, Owner | internal | A, B |
| 22 | 3C.RISEPath: automatisierte Tests, Cutover-Proben, Tricentis Tosca, Migrationstools | `portfolio/sap:items/rise-path` | Scope of Services, Technologies | internal | A, B |
| 23 | RISEPath-Referenz Einzelhandel: 5 Bluefield-Wellen; 3 von 5 live ohne Umsatzeinbuße (Stand laufend); Cutover-Downtime unter 30 h je Welle; 40 Kundenmitarbeitende als Key-User geschult | `portfolio/sap:references/rise-path-retail-bluefield-waves` | Value Delivered | internal | A, B |
| 24 | RISEPath-Referenz Pharma: GxP-konforme Konvertierung, 3 volle Probeläufe, keine GxP-Befunde, Custom Objects 1.900 → 640, Validierungsaufwand -30 % | `portfolio/sap:references/rise-path-pharma-validated-conversion` | Value Delivered | internal | A, B |
| 25 | 3C.CleanCore, Reifegrad 8/10, Owner Franziska Lechner; nutzungsbasierte Klassifizierung (retire/keep/remediate/move); ATC-Checks in Pipelines; Festpreis für Bereinigungspakete | `portfolio/sap:items/clean-core` | Scope of Services, Delivery Model, Maturity | internal | A, B |
| 26 | CleanCore-Referenz Chemie: 62 % der Custom Objects stillgelegt; Regressionszyklus 14 → 5 Wochen; 38.000 Objekte | `portfolio/sap:references/clean-core-chemicals-custom-code-reduction` | Value Delivered | internal | A, B |
| 27 | 3C.FixedScope, Reifegrad 10/10, Owner Oliver Brennan; Meilensteinzahlung mit Abnahmekriterien; Change Requests in 5 Arbeitstagen; Risiko-Puffer 8–15 %; Laufzeit bis 36 Monate; Gewährleistung 3–6 Monate; Voraussetzung: unterschriebene Scope-Baseline | `portfolio/commercial-models:items/fixed-scope` | Pricing Logic, Differentiators, Contract Mechanics, Maturity, Owner | internal | A, B |
| 28 | FixedScope-Referenz Automotive: 8 Länder-Cutover in Fenstern; Endkosten innerhalb 1,5 % des Festpreises; Change Requests < 5 % des Vertragswerts | `portfolio/commercial-models:references/fixed-scope-automotive-erp-migration` | Value Delivered | internal | A, B |
| 29 | FixedScope-Referenz Bank: 1.900 Workloads in 11 Festpreis-Wellen; 92 % der Meilensteine beim ersten Review abgenommen | `portfolio/commercial-models:references/fixed-scope-banking-workload-migration` | Value Delivered | internal | A, B |
| 30 | 3C.OutcomeShare, Reifegrad 5/10, Owner Felix Ostermann; 15–30 % der Gebühren at risk; Gainshare 10–30 %; Baseline-Pflicht; Voraussetzung: Incident- und Verfügbarkeits-Baselines mit Historie | `portfolio/commercial-models:items/outcome-share` | Pricing Logic, Suitable Items, Maturity | internal | A, B |
| 31 | Kommerzielle Grundsätze: EUR, Indexierung jährlich im Korridor 2–5 %, Zahlungsziel 30 Tage | `portfolio/commercial-models:overview/commercial-principles` | Principles | internal | A, B |
| 32 | Deal Governance: Deal Desk prüft Angebote über 1 Mio. EUR TCV und Abweichungen; Freigabestufen bis 5 Mio. (Deal Desk Lead), bis 25 Mio. (Commercial Board), darüber Executive Committee; Haftungsdeckel und Outcome-Baselines brauchen Legal- und Finance-Freigabe | `portfolio/commercial-models:overview/commercial-principles` | Deal Governance | internal | B |
| 33 | Listen-Tagessatzbänder (Blended EUR 650–1.050/Tag; Onshore Consultant EUR 900–1.250) | `portfolio/commercial-models:overview/commercial-principles` | Rate Bands | internal | B |
| 34 | 3C.AppRun, Reifegrad 10/10, Owner Vikram Choudhary; Incident, Problem, Change, Release; über 450 Anwendungen in 40 Ländern; Wissensmanagement und Onboarding-Playbook | `portfolio/operations:items/app-run` | Summary, Service Scope, Differentiators, Maturity | internal | A, B |
| 35 | AppRun-Service-Levels: P1 Reaktion 15 min, Wiederherstellung 4 h; 24/7 für P1; Verfügbarkeitsziel 99,9 %/Monat | `portfolio/operations:items/app-run-service-levels` | Service Levels | internal | A, B |
| 36 | AppRun-Referenz Chemie: ein Service Desk für 120 SAP-Anwendungen; P1-Incidents -58 %; Wissensdatenbank und Onboarding-Playbook, neue Teams in Wochen eingearbeitet | `portfolio/operations:references/app-run-chemicals-sap-ams` | 3C Solution, Value Delivered | internal | A, B |
| 37 | 3C.ManagedCloud, Reifegrad 10/10, Owner Rosa Imbriani; 24/7/365; P1 Reaktion 15 min, Wiederherstellung 4 h; Verfügbarkeitsziel 99,95 %/Monat; Sovereign-Option mit EU-ansässigen Betreibern und kundeneigenen Schlüsseln | `portfolio/operations:items/managed-cloud` und `portfolio/operations:items/managed-cloud-service-levels` | Service Levels, Service Scope, Differentiators, Maturity | internal | A, B |
| 38 | ManagedCloud-Referenz Automotive: Verfügbarkeit 99,5 % → 99,96 %; IT-bedingte Werksstillstände halbiert; kritische Systeme in eigenem 24/7-Tier | `portfolio/operations:references/managed-cloud-automotive-hybrid-cloud-operations` | 3C Solution, Value Delivered | internal | A, B |
| 39 | 3C.AutonomousOps, Reifegrad 3/10, Owner Ayesha Siddiqui; P1-Wiederherstellung 1 h nur für freigegebene Runbook-Klassen, sonst 4 h; Verfügbarkeit Plattform 99,9 %/Monat | `portfolio/operations:items/autonomous-ops` | Service Levels, Maturity | internal | A, B |
| 40 | Evaluation Harness: Testsets getrennt von Tuning-Daten; Akzeptanzschwellen vor dem Test festgelegt; Evidence Packs; fehlgeschlagene Gates blockieren Freigabe; Wiederholung bei jeder Änderung | `portfolio/ai:blueprints/evaluation-harness` | Guardrails, Flow | internal | A, B |
| 41 | 3C.Distill, Reifegrad 4/10, Owner Kenji Morimoto; kompakte Fachmodelle, Daten und Modellgewichte bleiben beim Kunden | `portfolio/ai:items/distill` | Summary, Maturity | internal | B |

## Nicht dokumentiert (keine Nummer, keine Aussage in A)

- Versionsstand LogiCore (ECC oder S/4HANA) – in den geöffneten Konzepten nicht genannt.
- Standardisierte Oracle-zu-HANA-Datenbankmigration als eigenes 3C-Angebot – nicht gefunden (3C.RISEPath und 3C.CleanCore decken Nachbarthemen ab).
- Wiederherstellung P1 in höchstens 2 h als Standard – nicht dokumentiert (Standard 4 h; AutonomousOps 1 h nur für freigegebene Klassen).
- Rückfall auf Oracle in höchstens 2 h – nicht dokumentiert.
- Messbarer Produktivitätsgewinn von KI in Test und Dokumentation (R9) – nicht dokumentiert.
- Zwei benannte Personen je kritischem Bereich (R5) – nicht dokumentiert, nur Playbook-Beleg [36].

## Zahl der Quellen

- Verbundene Bundles: 6 (`account/ferrostahl`, `portfolio/ai`, `portfolio/cloud`, `portfolio/commercial-models`, `portfolio/operations`, `portfolio/sap`). Davon genutzt: 5 (`portfolio/cloud` nur in der Suche gesichtet, nicht zitiert).
- Nicht verbunden und nicht genutzt: `account/alutech`, `portfolio/robotics`, `portfolio/web`.
- Geöffnete Konzepte: 40. Belege in dieser Karte: 41 Nummern, die sich auf die oben genannten Konzepte stützen.
