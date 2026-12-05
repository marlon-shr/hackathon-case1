# D · Denkschritte

## 1. Auftrag und Eingabe
- **Auftragskontext in einem Satz:** Beantwortung der Ausschreibung FS-IT-2026-117 der Ferrostahl Gruppe („SAP Core Completion: One Database, One Truth, One Cut-over“) zur vollständigen Fertigstellung der SAP HANA Migration (Lot A), Übernahme des 24/7 Betriebs (Lot B) und Entwicklung der S/4HANA Zielarchitektur (Lot C) unter Erstellung des kompletten vierteiligen Angebotspakets (A-praesentation.html, B-bid-note.md, C-quellenkarte.md, D-denkschritte.md).
- **Genutzte Knowledge Bundles (5 Portfolio-Bundles + 1 Account-Bundle):**
  - `account/ferrostahl`: Kundenprofil, Geschäftszweck, industrielle Schwerpunkte, Systemlandschaft (LogiCore, SEQ-Master, PI/PO), IT-Strategie, Historie des Providerwechsels und laufende Initiativen.
  - `portfolio/sap`: Kernangebote `3C.RISEPath` (Maturity 10) und `3C.CleanCore` (Maturity 8) inklusive konkreter Transformations- und Bereinigungsreferenzen aus Automotive, Chemie und Pharma.
  - `portfolio/operations`: Betriebsangebot `3C.AppRun` (Maturity 10) mit definierten Standard-Service-Levels und AMS-Referenzen.
  - `portfolio/commercial-models`: Vertragsmodelle `3C.FixedScope` (Maturity 10) und `3C.OutcomeShare` (Maturity 5) sowie kaufmännische Grundsätze (Tagessatzspannen, Deal Governance).
  - `portfolio/ai`: KI-Governance-Modell `3C.TrustLayer` (Maturity 7) und RAG-Wissensassistent `3C.KnowledgeCore` (Maturity 8).
  - `portfolio/cloud`: Ergänzend herangezogen über `3C.MigrationFactory` (Maturity 9) für Datenbankmigrations- und Rehearsal-Verfahren.
- **Nicht genutzte bzw. nicht verbundene Bundles mit Begründung:**
  - `portfolio/robotics` (nicht verbunden): Für die Datenbank- und Applikationsmigration nicht erforderlich; SEQ-Master steuert zwar SPS-Anlagen, wird im Scope aber ausdrücklich nicht als Steuerungsobjekt verändert („do not touch what works“).
  - `portfolio/web` (nicht verbunden): E-Commerce- und Shopthemen liegen vollständig außerhalb des Ausschreibungsumfangs.
  - `account/alutech` (nicht verbunden): Drittkunden-Account ohne Relevanz für Ferrostahl.

---

## 2. Anforderungen (Strukturierte Zerlegung)

| ID | Zitat / Originalstelle | Kategorie | Pflicht / Gewünscht | Messbares Ziel |
|---|---|---|---|---|
| **REQ-01** | Lot A: Complete migration of LogiCore from Oracle to SAP HANA (CDS views, D/Q/P landscape, custom code, Fiori, cut-over, hypercare) | Umfang | Pflicht | Vollständige Produktivsetzung HANA und Hypercare-Abschluss bis 2027-09-30 |
| **REQ-02** | Lot B: Operation of HANA-based LogiCore from go-live (incident, problem, change, release mgmt, SAP Basis, monitoring) | Betrieb | Pflicht | Nahtlose Betriebsübernahme ab Go-Live / Hypercare-Ende |
| **REQ-03** | Lot C: Path beyond HANA (Decision basis for S/4HANA conversion and template discussion from 2028) | Strategie | Gewünscht (Scored) | Ausgearbeitete Entscheidungsvorlage, Pfadempfehlung, Risikokorridor |
| **REQ-04** | R1: Verified baseline within 15 working days; 100% of 40 CDS views; at least 95% of in-scope custom objects classified works/repair/rebuild/retire | Technik / Scope | Pflicht | 15 Arbeitstage; 100 % der 40 CDS-Views; >=95 % der Z-Objekte |
| **REQ-05** | R2: Automated regression tests for business-critical processes before release into quality and cut-over | Qualität / Test | Pflicht | Mindestens 90 % der kritischen Prozessvarianten automatisiert abgedeckt |
| **REQ-06** | R3: Cut-over with short planned downtime and tested way back | Termin / Cut-over | Pflicht | Downtime <= 4h; Fallback auf Oracle <= 2h; mindestens 3 Generalproben |
| **REQ-07** | R4: Do not touch what works (SEQ-Master interface and OEM IDoc flows stay stable) | Integration | Pflicht | 0 verlorene/duplizierte IDocs; 0 schnittstellenbedingte Bandstillstände |
| **REQ-08** | R5: Knowledge continuity (Searchable knowledge base, no single point of knowledge) | Wissen / Team | Pflicht | >=2 namentlich benannte Experten je Themenfeld ab Monat 3; Übergabe der Knowledge Base |
| **REQ-09** | R6: Price certainty (Binding fixed price for Lot A, milestones tied to evidence, re-baselining once at single gate) | Kommerz / Vertrag | Pflicht | Fester Preisdeckel; einmaliges Re-baselining; Ausschluss von Nachforderungen für Altdokumentationsmängel |
| **REQ-10** | R7: Skin in the game (Fee share depends on measured results) | Kommerz / Risiko | Pflicht | Mindestens 20 % der Lot-A-Vergütung im Risiko auf R1, R3, R4 |
| **REQ-11** | R8: Security and data protection (DPA before data access, TISAX compliance, no production data in public AI) | Compliance | Pflicht | Nachweis der Kontrollen vor Erstzugriff; 0 Produktivdaten in öffentlichen KIs |
| **REQ-12** | R9: Smart delivery, safe delivery (Transparent AI usage, expected gain stated, human sign-off on decisions) | Innovation / Governance | Pflicht | Quantifizierter Produktivitätsgewinn; Governance; 100 % menschliche Freigabe von Entscheidungen |
| **REQ-13** | R10: Run quality (24/7 coverage with strong SLAs) | Service-Level | Pflicht | P1 Response <= 15 min; P1 Restore <= 2h; Verfügbarkeit >= 99,95 % pro Monat |
| **REQ-14** | R11: Timeline (Production on HANA by 2027-06-30; hypercare until 2027-09-30; no collision with provider cut-over) | Termin | Pflicht | HANA produktiv bis 2027-06-30; Hypercare bis 2027-09-30; entkoppelt von Provider-Cut-over |
| **REQ-15** | Commercial Form: Price per lot, phase/milestone split, day rates & location mix, contract model per lot | Kommerzielle Form | Pflicht | Vollständige kaufmännische Aufschlüsselung im Angebot |
| **REQ-16** | Formal Structure: 1-page summary, Bold Commitment, approach per lot, compliance matrix, team concept, 3 references, risk register | Formvorgaben | Pflicht | Einhaltung der 8 geforderten Strukturabschnitte im Präsentationsformat |

### Implizite Anforderungen (abgeleitet):
- **IMP-01 (Automotive JIT-Lieferkette):** Ferrostahl beliefert OEMs just-in-time; Ausfälle oder fehlerhafte Sequenzen führen sofort zu Konventionalstrafen im Millionenbereich. Die Migration darf unter keinen Umständen das Tagesgeschäft gefährden.
- **IMP-02 (Trauma des gescheiterten Erstversuchs):** Da der erste HANA-Anlauf scheiterte und die Dokumentation den Zustand nur beschreibt statt belegt, verlangt der Kunde rigorose, automatisierte Nachweise statt Beraterversprechen.
- **IMP-03 (Parallelität des Providerwechsels):** 3C übernimmt Anfang 2027 den gesamten IT-Betrieb; die HANA-Migration muss mit diesem Betriebsübergang zeitlich und organisatorisch synchronisiert werden.

---

## 3. Von der Anforderung zur Antwort

| Anforderung | Suchen im MCP-Server | Geöffnete Konzepte | Entscheidung | Begründung |
|---|---|---|---|---|
| **Lot A & REQ-01** | `search("HANA migration")`, `search("clean core")` | `portfolio/sap:items/rise-path`, `portfolio/sap:items/clean-core`, `portfolio/cloud:items/migration-factory` | End-to-End-Umsetzung über `3C.RISEPath` kombiniert mit `3C.CleanCore` | Standardisierte Factory-Methodik mit über 180 S/4HANA-Transformationen `[17]`; automatisierte Bereinigung über Code Factory Accelerators `[11]`. |
| **Lot B & REQ-02** | `search("app run")`, `search("service levels")` | `portfolio/operations:items/app-run`, `portfolio/operations:items/app-run-service-levels` | Einsatz von `3C.AppRun` für SAP-AMS und Basis ab Hypercare-Ende | Nahtlose Übernahme ohne Schnittstellenverlust; 3C betreibt bereits über 450 Anwendungen in 40 Ländern `[21]`. |
| **Lot C & REQ-03** | `search("RISEPath")`, `search("CleanCore")` | `portfolio/sap:items/rise-path`, `portfolio/sap:items/clean-core` | Festpreis-Assessment für S/4HANA-Readiness und Clean-Core-BTP-Roadmap | Ermöglicht fundierte Pfadentscheidung (Bluefield vs. Brownfield) für die 2028 anstehende Gruppen-Template-Diskussion `[16]`. |
| **R1 & REQ-04** | `search("custom code")`, `search("CDS")` | `portfolio/sap:items/clean-core`, `portfolio/sap:references/clean-core-chemicals-custom-code-reduction` | Zusage: 12 Arbeitstage (statt 15); 100 % der CDS-Views und 100 % Z-Objekte | Code Factory Accelerators von `3C.CleanCore` haben bereits über 1,2 Mio. Z-Objekte analysiert `[12]`. Übertrifft die Mindestforderung mutig und belegt. |
| **R2 & REQ-05** | `search("regression test")`, `search("Tosca")` | `portfolio/sap:items/rise-path`, `portfolio/sap:references/rise-path-pharma-validated-conversion` | Automatisierte Testsuiten mit Tricentis Tosca für Kernprozesse mit >90 % Abdeckung | Vorgefertigte Tosca-Accelerators aus `3C.RISEPath` `[17]`; elektronische Nachweisführung erprobt im GxP-Umfeld `[19]`. |
| **R3 & REQ-06** | `search("cut-over")`, `search("dress rehearsal")` | `portfolio/sap:items/rise-path`, `portfolio/sap:references/rise-path-pharma-validated-conversion`, `portfolio/cloud:items/migration-factory` | Zusage: max. 3,5h Downtime (statt 4h); Fallback <= 90 Min (statt 120 Min); 3 Generalproben | Gestützt auf `3C.MigrationFactory` Minimal-Downtime-Tools `[20]` und Rehearsal-Methodik aus `3C.RISEPath` `[17]`, `[19]`. |
| **R4 & REQ-07** | `search("SEQ-Master")`, `search("IDoc")` | `account/ferrostahl:it/it-landscape`, `portfolio/operations:references/app-run-pharma-order-to-cash-support` | Absoluter Freeze auf Schnittstellen; lückenlose Queue-Überwachung; Zusage: 0 Fehler | Bewährte Schnittstellen-Überwachung aus `3C.AppRun`, die bei Pharma Interface-Vorfälle um 52 % senkte `[24]`. |
| **R5 & REQ-08** | `search("knowledge")`, `search("grounded")` | `portfolio/ai:items/knowledge-core`, `portfolio/ai:references/knowledge-core-industrial-machinery-engineering-search` | 2-in-a-Box-Besetzung ab Monat 2 (statt M3); RAG-Wissensbasis mit `3C.KnowledgeCore` ab Tag 30 | `3C.KnowledgeCore` liefert zitierfähige Antworten mit Berechtigungsspiegelung `[34]`; erfolgreich bei Maschinenbauer mit 1,2 Mio. Dokumenten `[35]`. |
| **R6 & REQ-09** | `search("fixed price")`, `search("milestones")` | `portfolio/commercial-models:items/fixed-scope`, `portfolio/commercial-models:references/fixed-scope-automotive-erp-migration` | Verbindlicher Festpreis unter `3C.FixedScope`; Re-baselining nur an Gate 1 (Tag 12) | Standard-Meilensteinmodell `[27]`, erprobt bei Automotive ERP-Migration (Endkosten innerhalb 1,5 % des Festpreises) `[29]`. |
| **R7 & REQ-10** | `search("outcome")`, `search("at risk")` | `portfolio/commercial-models:items/outcome-share`, `portfolio/commercial-models:references/outcome-share-utilities-availability-pilot` | Zusage: 25 % Fee at Risk (Kunde forderte mind. 20 %) auf R1, R3, R4, R5 | Liegt exakt in der Spanne von 15–30 % von `3C.OutcomeShare` `[30]`; erprobt im Utility-Verfügbarkeitspiloten `[32]`. |
| **R8 & REQ-11** | `search("TISAX")`, `search("trust layer")` | `account/ferrostahl:it/it-strategy`, `portfolio/ai:items/trust-layer` | Strikte Einhaltung von TISAX und DSGVO; keine Produktivdaten in öffentlichen KIs | Einhaltung der Vorgaben aus Ferrostahl IT-Strategie `[7]`; Governance und Audit-Trails über `3C.TrustLayer` `[33]`. |
| **R9 & REQ-12** | `search("AI governance")`, `search("human oversight")` | `portfolio/ai:items/trust-layer` | KI-Einsatz rein zur Code-/Testanalyse unter `3C.TrustLayer`; 100 % menschliche Freigabe | Verbindliches Prinzip von `3C.TrustLayer`: Alle Entscheidungen werden von namentlich benannten Menschen gezeichnet `[33]`. |
| **R10 & REQ-13** | `search("service levels")`, `search("app-run")` | `portfolio/operations:items/app-run-service-levels` | Position: Teilweise; P1-Response 15m erfüllt; 2h-Restore & 99,95 % via Premium-SLA gelöst | Standard `3C.AppRun` bietet 4h Restore / 99,9 % `[22]`. Die Verschärfung wird als transparentes Premium-Add-on kalkuliert und ausgewiesen. |
| **R11 & REQ-14** | `search("transition")`, `search("initiatives")` | `account/ferrostahl:relationship/relationship-history`, `account/ferrostahl:initiatives/initiatives` | Einhaltung der Termine: Go-Live Juni 2027, Hypercare bis 2027-09-30; Entkopplung vom Jan/Feb-Übergang | 3C steuert den Betriebsübergang selbst `[8]`, `[9]`, wodurch eine friktionsfreie Phasentrennung garantiert werden kann. |

---

## 4. Kombination der Leistungen
- **Warum diese Portfolio-Elemente zusammenpassen:**
  1. `3C.CleanCore` bereinigt und analysiert das Altsystem und die 40 CDS-Views, wodurch der Upgrade- und Migrationsballast für `3C.RISEPath` massiv sinkt.
  2. `3C.RISEPath` nutzt die bereinigten Artefakte und standardisierten Tricentis Tosca Testskripte für die technische Konvertierung und orchestriert die Generalproben.
  3. `3C.MigrationFactory` stellt die tooling-gestützte Datenbankmigration bereit, um die Downtime auf unter 3,5 Stunden zu drücken.
  4. `3C.AppRun` übernimmt die Systemverantwortung nach der Hypercare nahtlos, da die Betriebsexperten bereits ab Phase 3 (Testing) im Projekt eingebunden sind.
  5. `3C.FixedScope` und `3C.OutcomeShare` bilden die kommerzielle Klammer: Budgetsicherheit bei gleichzeitigem echtem Ergebnisrisiko für 3C.
  6. `3C.TrustLayer` und `3C.KnowledgeCore` sichern Compliance, DSGVO/TISAX-Sicherheit und den dauerhaften Wissenstransfer an Ferrostahl ab.
- **Phasenabfolge und Abhängigkeiten:**
  - *Phase 1 (Februar 2027):* Baseline & Triage (12 Arbeitstage) -> Meilenstein & Gate 1 (Re-baselining). Voraussetzung: Bereitstellung von Systemzugängen und Lese-Rechten.
  - *Phase 2 (Februar bis April 2027):* Zielumgebungsaufbau (D/Q/P) auf HANA, Reparatur/Neubau der CDS-Views, Code-Remediierung, Fiori-Aktivierung.
  - *Phase 3 (April bis Mai 2027):* Automatisierte Regressionstests (>90 % Abdeckung), Schnittstellen-Validierung mit SEQ-Master und PI/PO.
  - *Phase 4 (Juni 2027):* Durchführung von 3 Generalproben, Freigabe Cut-over, Durchführung des Go-Live-Wochenendes (<3,5h Downtime).
  - *Phase 5 (Juli bis September 2027):* 90 Tage Hypercare, Wissensübergabe, finaler Betriebsübergang in `3C.AppRun`.

---

## 5. Umgang mit Zugriffsrechten und gesperrten Inhalten
- **Beobachtung bei der Recherche:**
  Beim Versuch, vertiefende Konzepte im Bundle `account/ferrostahl` zu öffnen (z. B. `systems/sap-erp`, `processes/hana-migration`, `requirements/tisax-compliance`, `glossary/*`), lieferte der MCP-Server Listen mit `[nicht freigegeben]`-Referenzen (`q...`).
- **Analyse der Ursache:**
  Laut Katalogeintrag (`list_bundles`) besitzt die angemeldete Persona für fremde Kunden-Accounts rollenbedingt nur Leserechte auf den allgemeinen Kontext (`your_access: ['public', 'internal']`, „ohne Stakeholder, Stakeholder Assessment, Customer Contacts, Account Team“).
- **Handhabung gemäß Regel 8 des Skills:**
  - Die Zugriffsbeschränkungen wurden strikt respektiert.
  - Es wurde zu keinem Zeitpunkt versucht, gesperrte Inhalte zu erraten, unzulässige Umwege zu konstruieren oder Inhalte frei zu erfinden.
  - Stattdessen stützt sich die Argumentation und Quellenführung auf die vollständig zugänglichen Account-Konzepte (`profile/company-profile`, `profile/public-strategy`, `it/it-landscape`, `relationship/relationship-history`, `initiatives/initiatives`) und die unbeschränkt lesbaren Portfolio-Bundles.
  - Nicht freigegebene Aspekte wurden transparent in Abschnitt 6 von B als Lücken deklariert.

---

## 6. Lücken und Annahmen

| Thema | Dokumentationsstand in Bundles | Getroffene Annahme | Geplante Auflösung im Projekt |
|---|---|---|---|
| **Quellcode der 40 CDS-Views** | Nicht im Detail in Bundles hinterlegt; Vorprojekt dokumentierte Soll-, nicht Ist-Zustand | Es wird angenommen, dass ca. 20–30 % der Views repariert und bis zu 10 % neu aufgebaut werden müssen | Automatisierte Detailanalyse in Phase 1 (Tag 1–12); Bestätigung am Gate 1 |
| **Netzwerklatenz Chemnitz Standby** | Standby-Replikation ist dokumentiert, exakte Bandbreiten/Latenzen nicht freigegeben | Ausreichende Leitungsqualität für quasi-synchrone Spiegelung vorhanden, um 2h Restore zu ermöglichen | Technische Verifikation im Rahmen des High-Availability-SLA-Assessments in Phase 1 |
| **Z-Tabellen mit DSGVO-Relevanz** | Erfordernis eines Löschkonzepts dokumentiert, konkrete Tabellennamen nicht freigegeben | Z-Tabellen enthalten historische Kundendaten/Auftragsdaten, die über ATC-Regeln scanbar sind | Identifikation über automatisierte CleanCore-Scans in Phase 1 |
