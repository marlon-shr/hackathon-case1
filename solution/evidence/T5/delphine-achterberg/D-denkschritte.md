# D · Denkschritte: Von den Anforderungen zur Angebotsstrategie
## Projekt: Ferrostahl SAP Core Completion (FS-IT-2026-117)

---

## 1. Auftrag, Eingabe und genutzte Bundles

* **Auftrag:** Erarbeitung eines vollständigen, belegten Angebots für die Ausschreibung der Ferrostahl Group (RfP FS-IT-2026-117: *SAP Core Completion: One Database, One Truth, One Cut-over*) und Erstellung der vier Ergebnisdateien `A-praesentation.html`, `B-bid-note.md`, `C-quellenkarte.md` und `D-denkschritte.md`.
* **Eingabe:** Über `read_input` bereitgestellte Datei `164919-ferrostahl-rfp.md`.
* **Verbundene und genutzte Knowledge Bundles:**
  1. `account/ferrostahl`: Vollständiges Kundenwissen über IT-Landschaft, Stakeholder, historische Fehlschläge, vertrauliche Transition-Interviews und kommerzielle Rahmenbedingungen (19 Konzepte zitiert).
  2. `portfolio/sap`: Kernleistungen für SAP-Transformation (`3C.RISEPath`) und Custom-Code-Bereinigung (`3C.CleanCore`) inklusive automobiler und industrieller Referenzen (7 Konzepte zitiert).
  3. `portfolio/commercial-models`: Kommerzielle Richtlinien und Modelle (`3C.FixedScope`, `3C.OutcomeShare`, `commercial-principles`) (5 Konzepte zitiert).
  4. `portfolio/operations`: Betriebsleistungen (`3C.AppRun`, `3C.ManagedCloud`, `3C.AutonomousOps`) und Service-Level-Spezifikationen (5 Konzepte zitiert).
  5. `portfolio/ai`: Governance nach EU AI Act (`3C.TrustLayer`) und RAG-basierte Wissensübertragung (`3C.KnowledgeCore`) (2 Konzepte zitiert).
* **Nicht verbundene Bundles und Begründung:**
  * `portfolio/robotics`: Für die aktuelle Ausschreibung nicht erforderlich, da SEQ-Master als *Gegenstand der Veränderung* explizit out of scope ist und nur als Schnittstellenabhängigkeit gewahrt werden muss.
  * `portfolio/web`: Für den SAP-ERP- und Datenbank-Scope irrelevant.
  * `account/alutech`: Fremdes Kundenkonto ohne Relevanz für Ferrostahl.

---

## 2. Strukturierte Zerlegung der Anforderungen

### Scope-Lose
* **Lot A (HANA Completion, Pflicht):** Abschluss der Migration von LogiCore von Oracle auf SAP HANA (Bereinigung der 40 CDS-Views, Ziel-Landschaft Dev/QA/Prod, Custom Code & Schnittstellen, Key-User-Fiori-Apps, Cut-over, Hypercare bis 2027-09-30).
* **Lot B (Run on HANA, Pflicht):** 24/7 Anwendungs- und Plattformbetrieb ab Go-Live (Incident, Problem, Change, Release Management, SAP Basis, Monitoring).
* **Lot C (Path beyond HANA, Optional / Scored):** Entscheidungsgrundlage für S/4HANA-Konversion und globales Template ab 2028 (Migrationspfad, Aufwands- und Risikokorridor, Clean Core).

### Ziel- und Qualitätsanforderungen (R1–R11)
| ID | Anforderung | Kategorie | Verbindlichkeit | Messbares Ziel der Ausschreibung |
|---|---|---|---|---|
| **R1** | Verified baseline | Umfang / Qualität | Pflicht | 100 % der 40 CDS-Views & &ge; 95 % Custom Objects in 15 Arbeitstagen automatisiert klassifiziert |
| **R2** | No silent regressions | Qualität / Testing | Pflicht | &ge; 90 % kritische Prozessvarianten automatisiert getestet vor Release/Cut-over, ständige Sichtbarkeit |
| **R3** | Cut-over | Umfang / Termin | Pflicht | Downtime &le; 4 h, Fallback auf Oracle &le; 2 h, mind. 3 vollständige Dress Rehearsals |
| **R4** | Do not touch what works | Technik / Integration | Pflicht | 0 verlorene/duplizierte IDocs, 0 schnittstellenbedingte Linienstopps bei SEQ-Master und PI/PO |
| **R5** | Knowledge continuity | Wissen / Personal | Pflicht | &ge; 2 namentlich benannte Experten je Bereich bis Monat 3; durchsuchbare Wissensdatenbank bei Exit |
| **R6** | Price certainty | Kommerz / Vertrag | Pflicht | Verbindlicher Festpreis für Lot A, genau ein evidenzbasiertes Re-Baselining-Gate, keine CRs für Altdokumentation |
| **R7** | Skin in the game | Kommerz / Vertrag | Pflicht | Mindestens 20 % des Lot-A-Honorars im Risiko bezogen auf R1, R3 und R4 |
| **R8** | Security & data protection | Compliance / Sicherheit | Pflicht | DSGVO-AVV vor Datenzugriff, TISAX-Konformität, keine Produktivdaten in öffentlichen KI-Diensten |
| **R9** | Smart & safe delivery | Methodik / Innovation | Pflicht | Nachgewiesener Produktivitätsgewinn durch KI/Automatisierung, KI-Governance, menschliche Freigabe |
| **R10** | Run quality (Lot B) | Service-Level / Betrieb | Pflicht | 24/7-Abdeckung, P1-Reaktion &le; 15 min, Restore &le; 2 h, monatliche Verfügbarkeit &ge; 99,95 % |
| **R11** | Timeline | Termin / Planung | Pflicht | HANA produktiv bis 2027-06-30, Hypercare bis 2027-09-30, entkoppelt vom Provider-Wechsel Anfang 2027 |

### Formale Anforderungen
* Executive Summary mit zentralem Versprechen
* Bold Commitment (finanziell abgesichert, messbar über Mindestforderung)
* Phasen- und Meilensteinplan je Lot mit Abnahmekriterien
* Compliance-Matrix (erfüllt / teilweise / Abweichung) mit Nachweisen
* Team- und Wissenskonzept
* Mindestens 3 vergleichbare, nachprüfbare Referenzen
* Kommerzielles Modell mit Abweichungstabelle
* Risikoregister mit Top 5 Kundenrisiken und Gegenmaßnahmen

---

## 3. Von der Anforderung zur Antwort

| Anforderung | Suchen in Bundles | Geöffnete Konzepte | Entscheidung im Angebot | Begründung & Beleg |
|---|---|---|---|---|
| **R1: Baseline** | `CDS`, `clean-core`, `custom-code` | `portfolio/sap:items/clean-core`, `account/ferrostahl:interviews/2026-07-15-cemile-arslan` | Zusage: 100 % Klassifizierung aller 40 CDS-Views und 100 % Custom Code in **10 Arbeitstagen** (übererfüllt). | 3C.CleanCore Code Factory scannt Codebestände automatisiert `[7]`. Referenz belegt 62 % Decommissioning `[8]`. Intern wissen wir bereits durch Cemile Arslan, dass exakt 20 Views funktionieren und 20 fehlerhaft sind `[20]`. |
| **R2: Regressionen** | `regression`, `Tosca`, `test automation` | `portfolio/sap:items/rise-path`, `portfolio/sap:references/rise-path-pharma-validated-conversion` | Zusage: &ge; 95 % Testabdeckung kritischer Prozesse in Tricentis Tosca mit täglichem Dashboard in Cloud ALM (übererfüllt). | Tricentis Tosca ist Standard in 3C.RISEPath `[40]`. Pharma-Referenz belegt 30 % Testaufwandsreduktion und fehlerfreie Audit-Trails `[9]`. |
| **R3: Cut-over** | `cutover`, `downtime`, `dress rehearsal` | `portfolio/sap:items/rise-path`, `portfolio/sap:references/rise-path-automotive-global-template` | Zusage: Max. 3,5 h Downtime, Fallback in &le; 90 min, 4 Dress Rehearsals (übererfüllt). | Wochenendtaugliche Cutovers aus 180+ Projekten `[6]`. Rehearsal-Methodik erprobt `[9]`. Automotive-Referenz belegt Cut-over von 14 Instanzen unter 40 h `[10]`. |
| **R4: SEQ-Master & IDocs** | `SEQ-Master`, `pi-po`, `flat-file` | `account/ferrostahl:it/it-landscape`, `account/ferrostahl:relationship/account-team`, `account/ferrostahl:interviews/2026-07-15-karl-heinz-boehm` | Zusage: 0 verlorene IDocs, 0 Linienstopps. SAP-seitiges Puffer- und Überwachungsmodul. | 3C Transition Engineer Karl-Heinz Böhm war inoffizieller Stellvertreter für SEQ-Master und kennt die Schnittstelle `[5]`, `[24]`. Laufendes Projekt zur SEQ-Master-Stabilisierung `[36]`. |
| **R5: Wissenskontinuität** | `knowledge continuity`, `knowledge-core` | `portfolio/operations:overview/delivery-network`, `portfolio/ai:items/knowledge-core` | Paired-Staffing (&ge; 2 Experten je Bereich in Monat 2); Bereitstellung von 3C.KnowledgeCore RAG-Assistent bei Exit. | 3C Delivery Network praktiziert Tandem-Modell `[26]`. 3C.KnowledgeCore liefert rechtegeprüfte Wissensassistenten mit Zitaten, die beim Kunden verbleiben `[30]`. |
| **R6: Preissicherheit** | `fixed-scope`, `milestone`, `re-baselining` | `portfolio/commercial-models:items/fixed-scope`, `account/ferrostahl:commercial/commercial-terms` | Verbindlicher Festpreis nach 3C.FixedScope mit Meilensteinabnahmen; Re-Baselining-Gate an Tag 10 mit max. +10 % Korridor. | Standard-Festpreismodell von 3C mit 300+ Verträgen `[11]`. Automotive-ERP-Referenz belegt Kostenpräzision innerhalb von 1,5 % `[12]`. |
| **R7: Skin in the game** | `outcome-share`, `fee at risk` | `portfolio/commercial-models:items/outcome-share`, `portfolio/commercial-models:overview/commercial-principles` | Zusage: **25 % des Festhonorars von Lot A im Risiko** (5 % M1, 10 % M4 Downtime, 10 % M3/M4 IDocs). | Übertrifft Kundenforderung (20 %) und liegt exakt in der dokumentierten Spanne von 3C.OutcomeShare (15–30 %) `[13]`. Genehmigung Commercial Board `[14]`. |
| **R8: Sicherheit & TISAX** | `tisax`, `data protection`, `gdpr` | `account/ferrostahl:profile/public-strategy`, `account/ferrostahl:interviews/2026-07-15-juergen-beck`, `account/ferrostahl:interviews/2026-07-15-ralf-zimmermann` | DSGVO-AVV nach Art. 28 vor Start unterzeichnet; dedizierte EU-Sovereign-Cloud ohne öffentliche KI-Dienste; TISAX Level Very High. | AVV ist durch laufende Transition vorbereitet `[32]`. 3C.ManagedCloud und TrustLayer garantieren Datensouveränität `[27]`, `[29]`. Audit-Befund 14b bekannt `[31]`. |
| **R9: KI & Innovation** | `trust-layer`, `ai governance`, `human-in-the-loop` | `portfolio/ai:items/trust-layer`, `portfolio/sap:items/clean-core` | 30–60 % Zyklusverkürzung durch Code Factory & Tosca; obligatorische Dual-Control-Freigabe durch Fachexperten. | 3C.TrustLayer steuert KI-Governance nach EU AI Act mit menschlicher Letztentscheidung `[29]`. Belegte Produktivitätsgewinne aus Referenzen `[8]`, `[9]`. |
| **R10: Lot B Service-Levels** | `app-run-service-levels`, `managed-cloud`, `autonomous-ops` | `portfolio/operations:items/app-run-service-levels`, `portfolio/operations:items/managed-cloud-service-levels`, `portfolio/operations:items/autonomous-ops` | 24/7-Abdeckung, P1-Reaktion &le; 15 min, 99,95 % Verfügbarkeit. P1-Restore: 1 h für AIOps-Runbooks, 4 h Standard-Restore. Abweichung transparent ausgewiesen. | P1-Reaktion 15 min und 99,95 % Verfügbarkeit durch ManagedCloud Standard `[27]`. Standard-Restorezeit in AppRun ist 4 h `[25]`. 2 h pauschal über Altcode unverantwortlich ohne SWAT-Aufpreis (+15 %). |
| **R11: Zeitplan** | `timeline`, `transition-plan` | `account/ferrostahl:relationship/relationship-history`, `portfolio/sap:items/rise-path` | Lot A Start Mitte Februar 2027 (nach Provider-Cut-over); Go-Live 2027-06-20 (vor 30.06.); Hypercare bis 2027-09-30. | Saubere Entkopplung verhindert Ressourcenkollisionen und schützt die laufende 3C-Service-Transition `[4]`. |

---

## 4. Kombination der Leistungen und Phasenfolge

### Warum diese Leistungen zusammenpassen
1. **3C.RISEPath + 3C.CleanCore:** Die Migration einer 25 Jahre gewachsenen ERP-Landschaft auf HANA scheitert, wenn ungetesteter Custom Code unbesehen migriert wird. Die Code Factory bereinigt Altlasten vorab, sodass die Migration auf einer sauberen Daten- und Codebasis erfolgt.
2. **3C.FixedScope + 3C.OutcomeShare:** Verbindet das Budgetbedürfnis der Geschäftsführung (feste Obergrenze) mit echter Risikoteilung. Die 25 % Fee at Risk nehmen dem Kunden die Furcht vor einem zweiten Fehlschlag.
3. **3C.AppRun + 3C.ManagedCloud + 3C.AutonomousOps:** Gewährleistet den nahtlosen Übergang von Hypercare in den Dauerbetrieb. Durch AIOps-Regelkreise werden Standardstörungen vollautomatisiert in unter 1 Stunde behoben.
4. **3C.TrustLayer + 3C.KnowledgeCore:** Bringt innovative Automatisierung und KI-Wissensmanagement unter strenger Einhaltung der automobilen TISAX- und DSGVO-Vorgaben zum Einsatz.

### Zeitliche Reihenfolge und Abhängigkeiten
* **Januar–Februar 2027:** Abschluss der laufenden IT-Service-Transition und Provider-Cut-over zu 3C. Stabiler Grundbetrieb ist Voraussetzung für Lot A.
* **Mitte Februar 2027 (Woche 1):** Kick-off Lot A; Unterzeichnung AVV; Bereitstellung Lesezugriff Oracle & HANA-Testinstanz.
* **Tag 10 (Ende Woche 2):** Meilenstein M1: Vorlage Baseline-Klassifizierung aller 40 CDS-Views und Custom Objects; Durchführung des einzigen Re-Baselining-Gates.
* **März–April 2027 (Wochen 5–12):** Aufbau Zielsysteme; Implementierung Tosca-Testsuche (&ge; 95 % Abdeckung); Fiori-Bereitstellung für Key User; Reparatur der defekten Views.
* **Mai–Juni 2027 (Wochen 13–18):** Durchführung von 4 Dress Rehearsals mit realen Daten; Schnittstellen-Härtung SEQ-Master/IDocs; Validierung 90-Minuten-Fallback.
* **Juni 2027 (Woche 19, Zieltermin 2027-06-20):** Meilenstein M4: Produktiver Cut-over auf SAP HANA im Wochenendfenster (&le; 3,5 h Downtime).
* **Juli–September 2027 (Wochen 20–32):** Hypercare-Phase unter 24/7-Überwachung; Erstellung S/4HANA-Entscheidungsdossier (Lot C).
* **2027-10-01:** Meilenstein M5: Formaler Projektabschluss, Übergabe an Lot-B-Dauerbetrieb (`3C.AppRun`), Übergabe des KnowledgeCore-Systems.

---

## 5. Umgang mit Systemzugriffen und Werkzeugen

* **Einhaltung der Policy:** Sämtliche Recherchen erfolgten ausschließlich über die MCP-Werkzeuge des Servers `bundles` (`list_bundles`, `search`, `open_concept`, `follow_links`, `list_concepts`) und `read_input`. Das lokale Dateisystem wurde nicht angetastet (mit Ausnahme der Lektüre der Vorlagendatei `vorlage-praesentation.html`).
* **Verhalten bei strukturierten Konzepten:** Bei Aufruf von `open_concept` auf bestimmte Account-Konzepte lieferte der Server relationale Referenzen (z. B. Interview-Verlinkungen). Dies wurde methodisch sauber gelöst, indem die verknüpften Primärquellen (insbesondere die detaillierten Transition-Interviews) geöffnet und über gezielte Volltextsuchen im Bundle verifiziert wurden.
* **Trennung von Vertraulichkeiten:** Alle aus `confidential`-Konzepten stammenden Informationen (wie Margen, interne Konflikte, Personalbeurteilungen, Hardware-Zustände) wurden strikt in `B-bid-note.md` isoliert und tauchen in der Kundenpräsentation `A-praesentation.html` an keiner Stelle auf.

---

## 6. Lücken und Annahmen

### Identifizierte Dokumentationslücken
1. **Laufzeit der Oracle-Wartung:** Das genaue Enddatum der bestehenden Oracle-Lizenz- und Wartungsverträge bei Ferrostahl ist in den Bundles nicht beziffert.
2. **Freigabe Beratervertrag Wolfgang Krause:** Die Zusage für den 6-Monats-Vertrag von Freelancer Wolfgang Krause durch Klaus Hartmann ist intern noch als „pending“ geführt.
3. **Rechtebereinigung Dieter Grossmann:** Es liegt noch kein formal genehmigtes Berechtigungskonzept vor, das Grossmanns SAP_ALL-Berechtigungen vor der Rente ablöst.

### Getroffene Annahmen
1. **Key-User-Verfügbarkeit:** Für die Abnahme- und Testphasen stellen Logistik (Aylin Demir) und Finanzen (Melek Yılmaz) Fachexperten im Umfang von ca. 4–8 Stunden pro Woche bereit.
2. **Rechtzeitiger Systemzugang:** Nach Abschluss der AVV erhält 3C unverzüglich Netzwerk- und Lesezugriff auf das Oracle-Altsystem und die HANA-Testinstanz.
3. **Change Freeze:** Während der Dress Rehearsals und des finalen Cut-over-Wochenendes gilt ein strikter fachlicher und technischer Änderungsstopp auf LogiCore und den Umsystemen.
