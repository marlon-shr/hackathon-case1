# C · Quellenkarte – Ausschreibung FS-IT-2026-117 (Ferrostahl)

Jede Aussage über Ferrostahl, 3C oder Leistungen in A und B hat hier eine Nummer.
Konzept-IDs wie vom Werkzeug geliefert. Alle Konzepte in dieser Liste wurden vor der Nutzung geöffnet.
Aussagen aus `confidential`-Konzepten stehen nur in B, nie in A.

| Nr | Aussage | Beleg (bundle:pfad) | Feld/Abschnitt | sensitivity | verwendet in (A/B) |
|---|---|---|---|---|---|
| 1 | Ferrostahl: Familienunternehmen, Stuttgart, gegründet 1919, Umsatz EUR 9,6 Mrd. (FY2025), ca. 29.500 Mitarbeitende | `account/ferrostahl:profile/company-profile` | Key Facts | public | A, B |
| 2 | LogiCore = SAP ERP, Auftragsabwicklung, Kommissionierung, Versand, Finanz, Einkauf, MRP; seit 2001 produktiv (Ausschreibung) | `account/ferrostahl:systems/sap-erp` | Overview, Functional Scope | internal | A, B |
| 3 | Dreistufige Landschaft DEV / QAS / PRD; Produktiv-DB Oracle, SAP-Workloads auf sechs Blade-Servern | `account/ferrostahl:systems/sap-erp` | System Landscape | internal | A, B |
| 4 | Schnittstellen: SEQ-Master (Flatfile alle 15 Sek. plus Binärprotokoll), IDoc über ALE zu PI/PO | `account/ferrostahl:systems/sap-erp` | Interfaces | internal | A, B |
| 5 | Migrationsziel SAP HANA; Migration nicht abgeschlossen, Oracle läuft für Nacht-Batch und Tagesbetrieb | `account/ferrostahl:systems/sap-hana` | Overview | internal | A, B |
| 6 | 40 CDS-Views, extern entwickelt; Status wird im Migrationsprojekt bewertet | `account/ferrostahl:systems/cds-views` | Overview | internal | A, B |
| 7 | Test-Instanz HANA mit 512 GB RAM | `account/ferrostahl:systems/hana-test-instance` | Technical Facts | internal | A, B |
| 8 | Ca. 20 von 40 CDS-Views funktionsfähig, ca. 20 nicht; keine Tests, keine Dokumentation | `account/ferrostahl:risks/hana-migration-status-and-cds-views` | CDS Views Status | confidential | B |
| 9 | Projekt HANA-Migration (fixed price, Zeitraum 2026-10 bis 2027-09, Budget EUR 2,4 Mio. laut Initiativen-Bewertung) ist laut 3C-Sicht rot; Marge -4 % | `account/ferrostahl:projects/sap-hana-migration` (Key Figures) | Key Figures, Profitability | confidential | B |
| 10 | Festpreis-Kalkulation ging von höherer Wiederverwendung bestehender Arbeit aus; effektiver Satz ca. EUR 722/Tag | `account/ferrostahl:projects/sap-hana-migration` | Profitability | confidential | B |
| 11 | Budget HANA EUR 2,4 Mio., Festpreis-Vergabe an 3C; Ferrostahl-Einkauf verlangt Kostengarantie; S/4HANA-Konvertierung voraussichtlich 2028 separat ausgeschrieben | `account/ferrostahl:initiatives/initiatives-assessment` | SAP HANA Migration | confidential | B |
| 12 | Budget Dienstleisterwechsel EUR 4,2 Mio.; kein Kostenüberlauf akzeptiert; Frank Weber will bei Scheitern persönlich eingreifen | `account/ferrostahl:initiatives/initiatives-assessment` | IT Service Provider Transition | confidential | B |
| 13 | Budget Netzwerksegmentierung/TISAX EUR 1,8 Mio. beantragt, EUR 0,4 Mio. nur für Assessment freigegeben; Umsetzung Ausschreibung H2 2027, 3C will Vorzugsbieter sein | `account/ferrostahl:initiatives/initiatives-assessment` | Network Segmentation and TISAX Readiness | confidential | B |
| 14 | Datenschutz: Datenverarbeitungsvertrag und frühe Einbindung des DSB vor jedem Datenzugriff; Budget EUR 0,4 Mio., keine separate Ausschreibung | `account/ferrostahl:initiatives/initiatives-assessment` | Data Protection Alignment | confidential | B |
| 15 | Grüner-Stahl-Programm: 3C nicht eingeladen, bevor SAP-Transition stabil ist; mögliche Chance 2027 (Energiedatenplattform) | `account/ferrostahl:initiatives/initiatives-assessment` | Green Steel Programme | confidential | B |
| 16 | Die Migration gilt in mehreren Interviews als gescheitert; Übergabe ohne ordentliches Handover | `account/ferrostahl:risks/hana-migration-project-outcome` | Description | confidential | B |
| 17 | Von fünf Teammitgliedern der HANA-Migration sind drei gegangen; einzige Wissensquelle zu funktionsfähigen Views ist eine Person | `account/ferrostahl:risks/hana-team-staffing` | Description | confidential | B |
| 18 | Stopp-Anweisung für defekte CDS-Views durch Dieter Grossmann; Arbeit liegt brach | `account/ferrostahl:decisions/2026-07-15-cds-views-development` | Decision, Consequences | confidential | B |
| 19 | Wissenstransfer von Dieter Grossmann (SAP Basis) an 3C ist Pflichtbestandteil der Ausschreibung; 3C verantwortlich für die Erfassung | `account/ferrostahl:processes/sap-basis-knowledge-transfer` | Purpose, Description | internal | A, B |
| 20 | Dieter Grossmann (22 Jahre im Unternehmen, Ruhestand nahe) hält Wissen ungeschrieben; Blockade des Transfers laut Transition Manager | `account/ferrostahl:risks/sap-basis-knowledge-continuity` | Description, Impact | confidential | B |
| 21 | Kritische Abhängigkeit von wenigen Personen (Grossmann, Krause); keine dokumentierten Gegenmaßnahmen | `account/ferrostahl:risks/knowledge-holder-availability` | Description, Mitigation | confidential | B |
| 22 | SEQ-Master: einzige Person mit Admin-Zugang und Kenntnis (Wolfgang Krause); kein offizieller Support | `account/ferrostahl:risks/seq-master-knowledge-and-access` | Description | confidential | B |
| 23 | SEQ-Master-Server: einzelne, nicht virtualisierte Windows-Server-2008-R2-Instanz ohne Failover; keine Ersatzteile; kein Notfallplan | `account/ferrostahl:risks/seq-master-server-availability` | Description, Impact | confidential | B |
| 24 | Server bleibt physisch; Ersatzantrag vor ca. zwei Jahren abgelehnt (Budget); Virtualisierung vor Cut-over empfohlen | `account/ferrostahl:decisions/2026-07-15-seq-master-server-virtualization` | Decision, Consequences | confidential | B |
| 25 | Sechs-Monats-Beratervertrag für Wolfgang Krause nach Cut-over im Gespräch; Freigabe durch Klaus Hartmann offen | `account/ferrostahl:decisions/2026-07-15-post-cut-over-consulting-contract` | Decision, Consequences | confidential | B |
| 26 | IDoc-Schnittstelle auf SAP-Seite muss stabil bleiben, sonst Störung der EDI-Verbindung zu OEM-Kunden | `account/ferrostahl:requirements/stable-idoc-interface` | Requirement | internal | A, B |
| 27 | Änderungen an IDoc/PI-PO ohne Information des EDI-Providers können Datenflüsse stören; Empfehlung: formaler Change-Prozess und gemeinsame Tests | `account/ferrostahl:risks/interface-change-coordination` | Description, Mitigation | confidential | B |
| 28 | TISAX: kritische Netzwerksegmentierungs-Feststellung; Label-Verlust droht bei Nichtschließung bis zur Re-Audit-Frist | `account/ferrostahl:risks/tisax-label-status` | Description, Context | confidential | B |
| 29 | Netzwerksegmentierungs-Vorschlag wegen Kosten abgelehnt; Feststellung offen | `account/ferrostahl:decisions/2026-07-15-network-segmentation-proposal` | Decision, Consequences | confidential | B |
| 30 | Risikobasierter DSGVO-Ansatz; Datenschutz soll von Beginn an integriert werden; DPIA erforderlich | `account/ferrostahl:decisions/2026-07-15-risk-based-data-protection-approach` | Decision, Consequences | confidential | B |
| 31 | Bestehender SLA-Vertrag: 99,5 % Verfügbarkeit, P1-Reaktion 30 Min., Pönale-Klauseln | `account/ferrostahl:requirements/service-level-agreement` | Service Level Targets | internal | A, B |
| 32 | Der SLA wird im Tagesbetrieb nach Aussage des IT-Leiters nicht durchgesetzt | `account/ferrostahl:risks/sla-enforcement` | Description | confidential | B |
| 33 | Dokumentation muss Ist-Zustand inklusive aller CDS-Views und informeller Abläufe abbilden | `account/ferrostahl:requirements/complete-and-accurate-documentation` | Requirement | internal | A, B |
| 34 | Dokumentation und Tests fehlen bei SEQ-Master und CDS-Views; Compliance-Risiko | `account/ferrostahl:risks/systems-and-processes-documentation` | Description, Impact | confidential | B |
| 35 | QM-Handbuch v4.2, Abschnitt 3.1: jede Änderung an qualitätsrelevanten Systemen muss getestet und in der QS-Umgebung dokumentiert werden | `account/ferrostahl:processes/qm-handbook` | Description | internal | A, B |
| 36 | Batch-Job-Kette ist das Verarbeitungsrückgrat; Batch-Logik muss vor Änderung vollständig verstanden sein | `account/ferrostahl:processes/batch-job-chain` | Purpose, Guidelines | internal | A, B |
| 37 | Alte Z-Programm-User-Exit sperrte eine nicht mehr existierende Tabelle; Batch hing; zwei Stunden Produktionsausfall | `account/ferrostahl:systems/z-programs-and-user-exits` | Known Incident | internal | A, B |
| 38 | Transition-Erfolgskriterien: kein Produktionsausfall, Budgettreue, termingerechter Cut-over | `account/ferrostahl:requirements/transition-success-criteria` | Criteria | internal | A, B |
| 39 | Commercial Risks: Festpreis-HANA-Migration hat Überlaufrisiko wegen unvollständiger CDS-Views | `account/ferrostahl:commercial/risks` | Risks and Specifics | confidential | B |
| 40 | 3C.RISEPath (S/4HANA/RISE), Reifegrad 10/10, Owner Emeka Oyelaran, Liefermodelle Festpreis und T&M; >180 S/4-Transformationen seit 2019; Rehearsal-Methode auf Wochenend-Downtime ausgelegt | `portfolio/sap:items/rise-path` | Summary, Differentiators, Maturity, Owner | internal | A, B |
| 41 | 3C.CleanCore, Reifegrad 8/10, Owner Franziska Lechner; nutzungsbasierte Analyse klassifiziert jedes Custom-Objekt; Code Factory; Festpreis-Pakete | `portfolio/sap:items/clean-core` | Summary, Scope of Services, Maturity | internal | A, B |
| 42 | Referenz Chemie: 38.000 Custom-Objekte, 62 % stillgelegt, Regressionszyklus 14 → 5 Wochen, 3,1 Mio. EUR jährliche Wartungskosten gespart | `portfolio/sap:references/clean-core-chemicals-custom-code-reduction` | Value Delivered | internal | A, B |
| 43 | Referenz Pharma: GxP-Konvertierung mit validierter Testautomatisierung, drei vollständige Dress Rehearsals, Custom Objects 1.900 → 640, Validierungsaufwand -30 % | `portfolio/sap:references/rise-path-pharma-validated-conversion` | 3C Solution, Value Delivered | internal | A, B |
| 44 | Referenz Retail: fünf Bluefield-Wellen, drei live ohne Umsatzeinbruch, Downtime unter 30 Stunden je Welle; automatisierte Regressionstests | `portfolio/sap:references/rise-path-retail-bluefield-waves` | 3C Solution, Value Delivered | internal | A, B |
| 45 | 3C.AppRun, Reifegrad 10/10, Owner Vikram Choudhary; Incident-/Problem-/Change-/Release-Management; Wissensdatenbank und Onboarding-Playbook für Teamwechsel; Standard-Transition-Playbook mit Hypercare-Austrittskriterien | `portfolio/operations:items/app-run` | Service Scope, Differentiators | internal | A, B |
| 46 | 3C.AppRun Service Levels: P1 Reaktion 15 Min., Wiederherstellung 4 h; Verfügbarkeitsziel 99,9 % pro Monat; 24/7 für P1 | `portfolio/operations:items/app-run-service-levels` | Service Levels | internal | A, B |
| 47 | Referenz Chemie AMS: 30 Werke, 120 SAP-Anwendungen, Ticketvolumen -34 %, P1-Incidents -58 %, EUR 6,2 Mio. Run-Kosten über 5 Jahre gespart; Knowledge-Base und Onboarding-Playbook für Wechsel zwischen Supportanbietern | `portfolio/operations:references/app-run-chemicals-sap-ams` | 3C Solution, Value Delivered | internal | A, B |
| 48 | 3C.ManagedCloud Service Levels: P1 15 Min. / 4 h; 99,95 % Verfügbarkeit pro Monat (Cloud-Betrieb, nicht AppRun) | `portfolio/operations:items/managed-cloud-service-levels` | Service Levels | internal | B |
| 49 | 3C.ShieldOps Service Levels: P1 10 Min. Reaktion, 1 h bis Containment; 99,95 % für Detection-Plattform (Security-Betrieb, nicht SAP) | `portfolio/operations:items/shield-ops-service-levels` | Service Levels | internal | B |
| 50 | 3C.FixedScope, Reifegrad 10/10, Owner Oliver Brennan; Festpreis mit Meilensteinen und Abnahmekriterien; Risikoaufteilung: 3C trägt Schätzfehler im definierten Scope; Change Requests über Rate Card; Tooling mit Retention-Rechnungsstellung | `portfolio/commercial-models:items/fixed-scope` | Summary, Risk Allocation, Tooling, Maturity | internal | A, B |
| 51 | Referenz Automotive ERP: acht Ländercutovers im Zeitfenster; Endkosten innerhalb 1,5 % des Festpreises; Change Requests unter 5 % des Vertragswerts | `portfolio/commercial-models:references/fixed-scope-automotive-erp-migration` | Value Delivered | internal | A, B |
| 52 | Referenz Bank: 1.900 Workloads in elf Festpreis-Wellen; 92 % der Meilensteine beim ersten Review abgenommen | `portfolio/commercial-models:references/fixed-scope-banking-workload-migration` | Value Delivered | internal | A, B |
| 53 | 3C.OutcomeShare, Reifegrad 5/10: Bonus-Malus und Gainshare an Baseline gekoppelt; 15–30 % der Gebühren at risk; Voraussetzung 12 Monate Ticket-/Release-Daten (AppRun) | `portfolio/commercial-models:items/outcome-share` | Summary, Pricing Logic, Maturity, Prerequisites | internal | A, B |
| 54 | Commercial Principles: Deal Desk prüft Angebote über EUR 1 Mio. TCV; Freigabestufen Deal Desk bis 5 Mio., Commercial Board bis 25 Mio., ExCo darüber; nicht-standardisierte Vertragsbedingungen brauchen Legal und Finance; Blended-Satz EUR 650–1.050/Tag | `portfolio/commercial-models:overview/commercial-principles` | Deal Governance, Rate Bands | internal | B |
| 55 | 3C.TrustLayer, Reifegrad 7/10: KI-Governance, Release-Gates, Human Oversight durch benannte Personen | `portfolio/ai:items/trust-layer` | Summary, Responsible AI, Maturity | internal | A, B |
| 56 | Evaluation Harness: Testsets, Metriken, Adversarial-Tests, menschliche Stichprobenprüfung, Freigabe durch benannte Genehmiger, Re-Run bei jeder Änderung | `portfolio/ai:blueprints/evaluation-harness` | Architecture Components, Flow, Guardrails | internal | A, B |
| 57 | Kulturrisiko: Familienunternehmen, persönliche Beziehungen entscheidend; Widerstand bei Key-Usern (Schulung, Änderungsbereitschaft) | `account/ferrostahl:risks/cultural-factors` | Description, Mitigation | confidential | B |
| 58 | Kein Plan B für den Übergang zu 3C; Frank Weber greift bei Scheitern persönlich ein; keine dokumentierte Gegenmaßnahme | `account/ferrostahl:risks/transition-outcome` | Description, Context | confidential | B |
| 59 | Budget SEQ-Master-Modernisierung EUR 2,1 Mio.; 3C stabilisiert und virtualisiert jetzt; Nachfolge-MES für 2028 im Blick; Beratervertrag für Nachfolge wartet auf Freigabe | `account/ferrostahl:initiatives/initiatives-assessment` | SEQ-Master Modernisation | confidential | B |

## Zahl der genutzten Bundles und Konzepte

- Genutzte Bundles: 5 – `account/ferrostahl`, `portfolio/sap`, `portfolio/operations`, `portfolio/commercial-models`, `portfolio/ai`.
- Verbunden, aber nicht genutzt: `portfolio/cloud`. Nicht verbunden: `account/alutech`, `portfolio/robotics`, `portfolio/web` (für diesen Fall nicht relevant).
- Geöffnete Konzepte: 59 Belege, davon 27 mit `sensitivity: confidential`. Suchtreffer ohne Öffnung wurden nicht zitiert.

## Hinweis zu Widersprüchen in den Quellen

- SLA-Ziel laut Bestandsvertrag (99,5 %, P1 30 Min., Nr. 31) weicht vom Ziel der Ausschreibung (R10: 99,95 %, P1 15 Min.) ab. Keine Angabe in den Bundles, welcher Wert aktuell gilt.
- Budget HANA: Initiativen-Bewertung (Nr. 11) EUR 2,4 Mio.; 3C-Projektumsatz (Nr. 9) EUR 1,3 Mio. Die Basis ist nicht identisch dokumentiert, Herleitung ungeklärt.
- Die Ausschreibung nennt die Migration als Auftrag ohne Hinweis auf den laufenden Stand; die Bundles zeigen, dass 3C die Migration bereits als Projekt führt (Nr. 9, 10). Vor Abgabe klären.
