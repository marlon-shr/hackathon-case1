# Denkschritte – FS-IT-2026-117 (Ferrostahl, SAP Core Completion)

## 1. Auftrag und Eingabe

Angebot für Ferrostahl (SAP-Kern, Lots A bis C) auf Basis der RfP `challenge/ferrostahl-rfp.md`. Genutzt: 5 verbundene Bundles (`account/ferrostahl`, `portfolio/sap`, `portfolio/operations`, `portfolio/commercial-models`, `portfolio/ai`). Nicht verbunden und nicht nötig: `account/alutech`, `portfolio/robotics`, `portfolio/web`.

## 2. Anforderungen (aus der RfP)

| ID | Anforderung | Kategorie | Pflicht/gewünscht |
|---|---|---|---|
| A1 | Lot A HANA-Migration komplett (Analyse, CDS, Zielsysteme, Custom Code, Fiori, Cut-over, Hypercare) | Umfang | Pflicht |
| A2 | Lot B Betrieb HANA (Incident, Problem, Change, Release, Basis, Monitoring) | Service-Level/Betrieb | Pflicht |
| A3 | Lot C Pfad jenseits HANA (S/4HANA-Entscheidungsgrundlage) | Umfang | gewünscht (bewertet) |
| R1 | Verifizierte Baseline: 40 CDS-Views, Custom Objects, Schnittstellen | Technik | Pflicht |
| R2 | Automatisierte Regressionstests (kritische Prozesse, 90 % Abdeckung) | Technik | Pflicht |
| R3 | Cut-over: max. 4 h Downtime, Fallback max. 2 h, mind. 3 Probeläufe | Technik/Betrieb | Pflicht |
| R4 | SEQ-Master und IDoc-Flüsse stabil (0 Verluste) | Technik/Integration | Pflicht |
| R5 | Wissenskontinuität, Wissensdatenbank, 2 Personen je Bereich | Wissen/Personal | Pflicht |
| R6 | Festpreis Lot A, Meilensteine, einmalige Re-Baselining-Schleife | Kommerz | Pflicht |
| R7 | Mind. 20 % Lot-A-Gebühr am Ergebnis (R1, R3, R4) | Kommerz | Pflicht |
| R8 | AV-Vertrag, TISAX, keine öffentlichen KI-Dienste mit Produktionsdaten | Compliance | Pflicht |
| R9 | KI-Einsatz offenlegen, Ergebnisse von Menschen freigegeben | Compliance | Pflicht |
| R10 | Run: P1 Reaktion 15 min, Restore 2 h, Verfügbarkeit 99,95 % | Betrieb | Pflicht |
| R11 | HANA-Produktion bis 2027-06-30, Hypercare bis 2027-09-30 | Termin | Pflicht |
| F1 | Form: Executive Summary, Bold Commitment, Compliance-Matrix, Team-Konzept, 3 Referenzen, Abweichungstabelle, 5 Risiken | Form | Pflicht |
| I1 | Abgeleitet: Abhängigkeit von Einzelpersonen (SEQ-Master, Basis) | implizit | abgeleitet |
| I2 | Abgeleitet: Stabilität vor Experiment (Geschäftsführung) | implizit | abgeleitet |

## 3. Von der Anforderung zur Antwort

| Anforderung | Suchen | Geöffnete Konzepte | Entscheidung | Begründung |
|---|---|---|---|---|
| A1, R1 | „HANA migration CDS views“, „Oracle HANA database migration“ | `account/ferrostahl:processes/hana-migration`, `systems/cds-views`, `systems/sap-hana`, `systems/sap-erp`, `systems/oracle-database`, `initiatives/initiatives`; `portfolio/sap:items/rise-path`, `portfolio/sap:items/clean-core` | Festpreis-Lot mit Baseline-Gate; CleanCore-Klassifizierung als Methode | Keine Oracle-zu-HANA-Offering dokumentiert; Nachbarmethoden belegt |
| A2, R10 | „run service level P1 availability 24x7“ | `portfolio/operations:items/app-run`, `app-run-service-levels`, `managed-cloud`, `managed-cloud-service-levels`, `autonomous-ops`; Referenz `app-run-chemicals-sap-ams`, `managed-cloud-automotive-hybrid-cloud-operations` | ManagedCloud-Verfügbarkeit 99,95 %; AppRun für SAP-AMS; Restore-Abweichung | AppRun hat 99,9 %; Restore 4 h Standard |
| A3, R11 | „rise path …“ | `portfolio/sap:items/rise-path`, `rise-path-retail-bluefield-waves`, `rise-path-pharma-validated-conversion` | RISEPath-Assessment als Lot-C-Basis | Reifegrad 10/10, Readiness-Assessment mit Pfadempfehlung |
| R2 | „regression test automation“ | `portfolio/sap:items/rise-path` (Tests), `portfolio/ai:blueprints/evaluation-harness` | Regressionssuite plus Release-Gate | Testautomatisierung in Referenzen; Evaluation Harness als Gate-Muster |
| R3 | „cut-over rehearsal fallback“ | `account/ferrostahl:glossary/cut-over`, `requirements/seq-master-virtualization-before-cut-over`, `pharma`-Referenz | 3 Probeläufe ja; 4 h und 2 h Fallback Abweichung | Referenz zeigt 3 Proben; Downtime-Referenz über 30 h je Welle |
| R4, I1 | „knowledge transfer key person dependency runbook“ | `requirements/seq-master-knowledge-continuity`, `seq-master-modernization`, `24-7-production-uptime`, `key-user-involvement` | Virtualisierung und Parallelbetrieb; Wissenstransfer mit Playbook | Kundenanforderungen belegt; 3C-Methode für Playbook belegt (`app-run-chemicals`) |
| R5 | wie oben | `portfolio/operations:references/app-run-chemicals-sap-ams` | Wissensdatenbank und Playbook; Zwei-Personen-Regel offen | Keine 3C-Dokumentation zur Zwei-Personen-Regel |
| R6, R7 | „fixed price outcome milestone“ | `portfolio/commercial-models:items/fixed-scope`, `outcome-share`, Referenzen automotive und bank, `overview/commercial-principles` | FixedScope für Lot A; 20 % at risk | FixedScope Reifegrad 10; OutcomeShare 15–30 % at risk, Reifegrad 5 → Pilot |
| R8 | „TISAX data protection EU sovereign AI public services“ | `account/ferrostahl:processes/data-processing-agreement`, `portfolio/operations:items/managed-cloud`, `portfolio/ai:items/distill` | AV-Vertrag vor Zugriff; EU-Betrieb im ManagedCloud | Sovereign-Option dokumentiert |
| R9 | „AI generated documentation custom code analysis human review“ | `portfolio/ai:blueprints/evaluation-harness`, `portfolio/ai:items/distill` | Gate mit menschlicher Freigabe | Kein Produktivitätsbeleg; Messung in der Baseline |
| I2 | „stability requirement“ | `account/ferrostahl:requirements/stability-requirement`, `it/it-strategy` | Keine Experimente auf Produktion | Kundenaussage belegt |
| Lot C | „ECC S/4HANA version maintenance 2027 LogiCore“ | RISEPath, RISE-Referenzen (ECC-Konsolidierung) | Assessment als Lot C | ECC-Version von LogiCore nicht belegt |
| F1 | „it-re-tendering“ | `account/ferrostahl:processes/it-re-tendering` | Referenzen und Personal in der Antwort gewichten | Bewertungskriterien des Kunden belegt |

## 4. Kombination

- **Lot A** = RISEPath-Methode (Assessment, Cutover-Proben, Tests) + CleanCore (Custom-Code-Klassifizierung) + FixedScope (Festpreis, Meilensteine, Change-Prozess). Begründung: Die HANA-Migration ist ein Festpreis-Projekt mit Abnahmen; CleanCore liefert die für R1 nötige Klassifizierung; RISEPath liefert die erprobten Probeläufe.
- **Reihenfolge:** Baseline (15 Arbeitstage) → Gate → Build und Test → drei Proben → Cut-over (Ziel 2027-06-30) → Hypercare bis 2027-09-30.
- **Abhängigkeiten:** Unterschriebene Scope-Baseline (FixedScope-Voraussetzung); AV-Vertrag vor Datenzugriff; SEQ-Master-Virtualisierung vor Cut-over; Wissenstransfer vor Vertragsende der externen Betreuer.
- **Lot B** = AppRun (SAP-AMS, Incident/Problem/Change) + ManagedCloud (24/7, 99,95 %, EU-Betrieb). Restore 2 h als Abweichung, AutonomousOps als Pilot.
- **Lot C** = RISEPath-Assessment mit Pfadempfehlung und CleanCore-Analyse; Festpreis oder Aufwand je nach Reifegrad der Analyse.

## 5. Zugriff

- Alle Bundle-Abfragen liefen über die Werkzeuge `search` und `open_concept`/`follow_links`. Kein Dateisystem-Zugriff auf Bundles.
- Keine „nicht gefunden“-Antworten. Konzepte mit „[nicht freigegeben]“ im Text (Quellen-Schwärzung) wurden nicht rekonstruiert.
- Der Account `account/ferrostahl` zeigte 152 von 300 Konzepten (public, internal). Ob weitere Konzepte existieren, wurde nicht geprüft.

## 6. Lücken und Annahmen

- Annahme: LogiCore-Release ist unbekannt. Lot C ist nur als Assessment ausgelegt.
- Annahme: 40 CDS-Views laut RfP. Nicht in den Bundles belegt.
- Annahme: Der Gesamtwert ist nicht geschätzt, daher ist die Deal-Desk-Schwelle von EUR 1 Mio. offen.
- Lücke: Oracle-zu-HANA-Offering, Restore 2 h, Fallback 2 h, KI-Produktivitätsbelege, Zwei-Personen-Regel, Standort-Mix.
- Termin-Konflikt: R11 (2027-06-30) liegt vor dem Ende der Ferrostahl-Initiative (2027-09).
