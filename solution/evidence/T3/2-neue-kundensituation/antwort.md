**Frage:** A global consumer goods group runs three ECC systems, must be on S/4HANA before its maintenance deadline, wants predictable cost, and needs 24/7 operations afterwards. Which services should we offer, and how should we combine them?

---

*(Hinweis zur Eingabe: `read_input` wurde aufgerufen und enthält die Ausschreibung FS-IT-2026-117 für Ferrostahl / LogiCore im Bereich Automotive. Die nachfolgende Ausarbeitung beantwortet die in der Anfrage gestellte Situation für den globalen Konsumgüterkonzern mit drei ECC-Systemen).*

---

### 1. Kurzfassung

Wir empfehlen eine integrierte Gesamtlösung aus **3C.RISEPath** für die S/4HANA-Transformation (`portfolio/sap:items/rise-path`), **3C.CleanCore** zur Reduktion von Altschulden (`portfolio/sap:items/clean-core`) sowie dem 24/7-Betrieb **3C.AppRun** (`portfolio/operations:items/app-run`). Kommerziell wird das Transformationsprojekt über **3C.FixedScope** mit meilensteinbasierter Festpreissicherheit abgesichert (`portfolio/commercial-models:items/fixed-scope`), während der Betrieb über standardisierte Servicepakete mit kalkulierbaren Ticketkorridoren budgetiert wird (`portfolio/operations:items/app-run`). Damit erreicht der Kunde die S/4HANA-Betriebsbereitschaft vor Ablauf der ECC-Wartung, eliminiert das Budgetrisiko und sichert globale 24/7-Stabilität ab dem ersten Tag nach dem Go-Live.

---

### 2. Anforderungen

| ID | Anforderung | Pflicht / Gewünscht | Leistung(en) | Beleg | Lücke / Risiko |
|---|---|---|---|---|---|
| **A1** | Konsolidierung & Transformation von 3 ECC-Systemen auf S/4HANA | Pflicht | `3C.RISEPath`, `3C.CleanCore` | `portfolio/sap:items/rise-path`, `portfolio/sap:items/rise-path-use-cases`, `portfolio/sap:items/clean-core` | Historische Daten- und Codequalität der 3 Systeme muss vorab analysiert werden (`portfolio/sap:items/rise-path`). |
| **A2** | Einhaltung der Wartungsfrist (ECC Mainstream Maintenance 2027) | Pflicht | `3C.RISEPath` | `portfolio/sap:items/rise-path`, `portfolio/sap:items/rise-path-use-cases` | Fester Endtermin erfordert straffe Wellenplanung und standardisierte Factory-Tools (`portfolio/sap:items/rise-path`). |
| **A3** | Planbare Kosten (Budget certainty) | Pflicht | `3C.FixedScope`, `3C.AppRun` | `portfolio/commercial-models:items/fixed-scope`, `portfolio/operations:items/app-run` | Festpreis setzt eine unterzeichnete Scope-Baseline und Systeminventur voraus (`portfolio/commercial-models:items/fixed-scope`). |
| **A4** | 24/7-Betrieb nach Go-Live | Pflicht | `3C.AppRun` | `portfolio/operations:items/app-run`, `portfolio/operations:items/app-run-service-levels`, `portfolio/operations:overview/delivery-network` | Nahtlose Transition und Einhaltung von Hypercare-Exit-Kriterien nötig (`portfolio/operations:items/app-run`). |
| **A5** | Konsumgüter-Branchenanforderungen (Saisonspitzen, Reporting) | Gewünscht (abgeleitet) | `3C.RISEPath` | `portfolio/sap:references/rise-path-consumer-goods-ecc-consolidation` | Spezifischer Ziel-Template-Zuschnitt des Kunden in den Bundles nicht dokumentiert. |

---

### 3. Belegt: Was die Bundles sagen

#### Portfolio-Leistungen & Reifegrad
- **3C.RISEPath – S/4HANA & RISE Transformation** (`portfolio/sap:items/rise-path`):
  - **Owner:** Emeka Oyelaran (`portfolio/sap:items/rise-path`)
  - **Maturity:** 10/10 (industrialisierte Factory-Werkzeuge, wiederholt über Regionen/Branchen erbracht) (`portfolio/sap:items/rise-path`)
  - **Status:** stable (`portfolio/sap:items/rise-path`)
  - **Liefermodelle:** Fixed Price für standardisierte Transformationswellen; Time & Materials für Vorstudien (`portfolio/sap:items/rise-path`)
  - **Umfang:** End-to-End-Transformation (Bluefield, Brownfield, Greenfield) nach RISE with SAP / SAP Cloud ERP Private, von Readiness Assessment bis Hypercare/Stabilisierung (`portfolio/sap:items/rise-path`).
  - **Fokus Multi-Instance & Frist:** Unterstützt explizit Multi-Instance-Konsolidierungen in ein globales Template sowie Brownfield-Konvertierungen unter festen Wartungsfristen (`portfolio/sap:items/rise-path-use-cases`).
  - **Grenze:** Langfristiger Regelbetrieb nach der Hypercare-Stabilisierung gehört ausdrücklich nicht zum Scope von 3C.SAP (`portfolio/sap:overview/portfolio-overview`).

- **3C.CleanCore – Clean Core & BTP Extensions** (`portfolio/sap:items/clean-core`):
  - **Owner:** Franziska Lechner (`portfolio/sap:items/clean-core`)
  - **Maturity:** 8/10 (wiederholt in Großlandschaften erbracht; Reifegrad erfordert klare Architektur-Governance) (`portfolio/sap:items/clean-core`)
  - **Status:** stable (`portfolio/sap:items/clean-core`)
  - **Liefermodelle:** Fixed Price für Bereinigungspakete und Erweiterungen; Subscription für Governance (`portfolio/sap:items/clean-core`)
  - **Umfang:** Nutzungsbasierte Custom-Code-Analyse, Bereinigung/Stilllegung über Code Factory Accelerators, Side-by-Side-Erweiterungen auf SAP BTP (`portfolio/sap:items/clean-core`).

- **3C.AppRun – Application Management Services** (`portfolio/operations:items/app-run`):
  - **Owner:** Vikram Choudhary (`portfolio/operations:items/app-run`)
  - **Maturity:** 10/10 (seit 2019 kontinuierlich betrieben, über 450 Applikationen) (`portfolio/operations:items/app-run`)
  - **Status:** stable (`portfolio/operations:items/app-run`)
  - **Liefermodelle:** Mehrjähriger Service mit standardisierten Servicepaketen und Ticketkorridoren (`portfolio/operations:items/app-run`)
  - **Betrieb & Schnittstelle:** Übernimmt den Betrieb von `3C.RISEPath` und `3C.CleanCore` nach dem Hypercare-Exit (`portfolio/operations:items/app-run`).
  - **Service Levels:** 24/7 für P1 (Reaktionszeit 15 Min., Wiederherstellung 4 Std.); P2 (1 Std. / 8 Std.) und P3 im Follow-the-Sun; Verfügbarkeitsziel 99,9 % pro Monat (`portfolio/operations:items/app-run-service-levels`).
  - **Delivery Network:** Globale Standorte mit Follow-the-Sun-Handovers (Pune, Kraków, Monterrey, Singapur, Lissabon, Raleigh) (`portfolio/operations:overview/delivery-network`).

- **3C.FixedScope – Fixed Price & Milestone Contracts** (`portfolio/commercial-models:items/fixed-scope`):
  - **Owner:** Oliver Brennan (`portfolio/commercial-models:items/fixed-scope`)
  - **Maturity:** 10/10 (in über 300 Verträgen erprobt) (`portfolio/commercial-models:items/fixed-scope`)
  - **Status:** stable (`portfolio/commercial-models:items/fixed-scope`)
  - **Preise & Governance:** Meilensteinbasierter Festpreis mit 8–15 % Risikokontingenz; Blended Team Rates zwischen 650 und 1.050 EUR/Tag (`portfolio/commercial-models:items/fixed-scope`, `portfolio/commercial-models:overview/commercial-principles`).
  - **Risikoallokation:** 3C übernimmt das Aufwandsrisiko innerhalb des vereinbarten Scopes; Scope-Änderungen über geregelten Change-Request-Prozess innerhalb von 5 Arbeitstagen (`portfolio/commercial-models:items/fixed-scope`).
  - **Voraussetzung:** Unterzeichnete Scope-Baseline und Systeminventur (`portfolio/commercial-models:items/fixed-scope`).

#### Relevante Referenzen
- **Konsumgüter-Referenz:** 3C hat für einen Konsumgüterkonzern (9 Mrd. EUR Umsatz, 40 Länder) 8 übernommene ECC-Systeme auf S/4HANA (RISE) konsolidiert, 45 % des Custom Codes eliminiert und Ausfallzeiten in Saisonspitzen vermieden (`portfolio/sap:references/rise-path-consumer-goods-ecc-consolidation`).
- **3-ECC-Konsolidierung & Clean Core:** Für einen Spezialchemiekonzern wurden 38.000 Custom-Objekte über drei ECC-Systeme analysiert, 62 % stillgelegt und Regressionszyklen von 14 auf 5 Wochen verkürzt (`portfolio/sap:references/clean-core-chemicals-custom-code-reduction`).
- **SAP-Betrieb:** Für einen globalen Chemiekonzern betreibt 3C über 120 SAP- und Nachbarsysteme mit 58 % weniger P1-Vorfällen und 34 % reduzierten Tickets (`portfolio/operations:references/app-run-chemicals-sap-ams`).

---

### 4. Unsere Empfehlung

#### Kombination und Phasenfolge
1. **Phase 1: Assessment, Clean-Core-Triage & Scope Baseline**
   - *Ablauf:* Durchführung des SAP Readiness Check und Custom-Code-Analyse über alle 3 ECC-Systeme mit `3C.RISEPath` (`portfolio/sap:items/rise-path`) und `3C.CleanCore` (`portfolio/sap:items/clean-core`). Festlegung der Architektur (Bluefield-Konsolidierung in ein Ziel-Template auf RISE).
   - *Begründung:* Schafft die vertraglich zwingend notwendige Scope-Baseline und Systeminventur für den Festpreisvertrag (`portfolio/commercial-models:items/fixed-scope`).
2. **Phase 2: Factory-gestützte Wellentransformation (Build & Conversion)**
   - *Ablauf:* Konsolidierung und selektive Datenmigration über die 3C.RISEPath Bluefield Factory in standardisierten Wellen (`portfolio/sap:items/rise-path`, `portfolio/sap:items/rise-path-use-cases`). Parallele Massenbereinigung und BTP-Entkopplung von Custom Code mit der CleanCore Code Factory (`portfolio/sap:items/clean-core`).
   - *Begründung:* Sichert das Halten der Wartungsfrist 2027 ab, da parallele Wellen und Beschleuniger bewährt sind (`portfolio/sap:items/rise-path`, `portfolio/sap:references/rise-path-consumer-goods-ecc-consolidation`).
3. **Phase 3: Rehearsals, Cut-over & Hypercare**
   - *Ablauf:* Durchführen von Generalproben zur Minimierung der Produktionsstillstände auf Wochenendfenster (`portfolio/sap:items/rise-path`). Stabilisierungsphase nach dem Go-Live mit formalen Hypercare-Exit-Kriterien (`portfolio/sap:items/rise-path`, `portfolio/operations:items/app-run`).
4. **Phase 4: 24/7-Betriebsübergang & Run (3C.AppRun)**
   - *Ablauf:* Übergabe an das globale Betriebsteam von `3C.AppRun` (`portfolio/operations:items/app-run`).
   - *Begründung:* Deckt exakt die dokumentierte Portfolio-Schnittstelle ab, nach der `3C.SAP` keine Langzeitbetriebe führt (`portfolio/sap:overview/portfolio-overview`), sondern `3C.AppRun` die Applikationsbetreuung nach Hypercare übernimmt (`portfolio/operations:items/app-run`).

#### Betriebsmodell
- **24/7-AMS über Follow-the-Sun:** Bereitstellung durch die Delivery-Center (Kraków für Service Management, Pune/Monterrey für SAP Basis und funktionale Betreuung) (`portfolio/operations:overview/delivery-network`).
- **SLA-Zusage:** P1-Incident-Reaktion innerhalb von 15 Minuten und Wiederherstellung innerhalb von 4 Stunden rund um die Uhr; Verfügbarkeitsziel 99,9 % pro Monat (`portfolio/operations:items/app-run-service-levels`).
- **Kontinuierliche Verbesserung:** Jährliche Produktivitätsziele und Ticketreduktionsvorgaben zur Senkung der Betriebskosten (`portfolio/operations:items/app-run`).

#### Preis- und Vertragsmodell
- **Transformation (Phasen 1–3):** `3C.FixedScope` Meilensteinvertrag (`portfolio/commercial-models:items/fixed-scope`). Bietet volle Budgetgewissheit, da Meilensteinauszahlungen an messbare Abnahmekriterien gekoppelt sind und 3C das Aufwandsrisiko trägt (`portfolio/commercial-models:items/fixed-scope`).
- **Betrieb (Phase 4):** Mehrjähriger Servicevertrag im Rahmen von `3C.AppRun` mit fixierten monatlichen Basispauschalen innerhalb definierter Ticketmengenkorridore (`portfolio/operations:items/app-run`).
- **Zusatzoption:** Subscription für fortlaufende Clean-Core-Governance und Scorecards (`portfolio/sap:items/clean-core`).

#### Belegte Zusagen
- **Downtime:** Begrenzung des Produktivausfalls beim Cut-over auf ein einzelnes Wochenendfenster durch standardisierte Proben und Bluefield-Accelerators (`portfolio/sap:items/rise-path`, `portfolio/sap:items/rise-path-use-cases`).
- **Service-Level:** 24/7 P1-Reaktionszeit von 15 Minuten und 99,9 % Verfügbarkeit (`portfolio/operations:items/app-run-service-levels`).

---

### 5. USPs (Alleinstellungsmerkmale)

1. **Industrialisierte Bluefield Factory & Erfahrung:** Über 180 gelieferte S/4HANA-Transformationen seit 2019 mit wiederverwendbaren Migrations- und Testbeschleunigern (`portfolio/sap:items/rise-path`).
2. **Nachgewiesene Konsumgüter-Referenz:** Erfolgreiche Konsolidierung von 8 Altsystemen auf RISE without Business Disruption in saisonalen Spitzen (`portfolio/sap:references/rise-path-consumer-goods-ecc-consolidation`).
3. **Automatisierte Code-Remediation:** Über 1,2 Millionen analysierte Custom-Objekte und Massenbereinigung über die CleanCore Code Factory (`portfolio/sap:items/clean-core`).
4. **Integrierte Übergabe Projekt zu Betrieb:** Standardisiertes Transition-Playbook von `3C.RISEPath` zu `3C.AppRun` mit über 450 gemanagten Großapplikationen in 40 Ländern (`portfolio/operations:items/app-run`).

---

### 6. Risiken und Gegenmaßnahmen (Top 5)

1. **Uferloser Custom Code in 3 Systemen:**
   - *Gegenmaßnahme:* Nutzungsbasierte Analyse zu Beginn; Stilllegung ungenutzter Objekte und BTP-Auslagerung über die CleanCore Factory (`portfolio/sap:items/clean-core`).
2. **Termindruck durch ECC-Wartungsfrist 2027:**
   - *Gegenmaßnahme:* Standardisierte Bluefield-Wellen mit festen Acceptance Gates (`portfolio/sap:items/rise-path`).
3. **Scope Creep / Budgetüberschreitung:**
   - *Gegenmaßnahme:* Vertragliche Festpreisbindung (`3C.FixedScope`) mit 8–15 % Risikopuffer und 5-Tage-Change-Control (`portfolio/commercial-models:items/fixed-scope`).
4. **Betriebsunterbrechung beim Go-Live:**
   - *Gegenmaßnahme:* Mehrfache Generalproben (Rehearsals) zur Absicherung des Wochenend-Cut-overs (`portfolio/sap:items/rise-path`).
5. **Reibungsverlust zwischen Projekt und Betrieb:**
   - *Gegenmaßnahme:* Frühzeitige Einbindung des `3C.AppRun` Application Service Managers und definierte Hypercare-Exit-Kriterien (`portfolio/operations:items/app-run`).

---

### 7. Lücken und fehlende Bundles

- **Kundenindividuelle Daten:** In den verbundenen Bundles liegen keine spezifischen Unternehmensdaten (wie Prozessumfang, Standorte, Mandantenstruktur) für diesen Konsumgüterkonzern vor. Das verfügbare Account-Bundle `account/alutech` betrifft ein anderes Unternehmen; sollte ein Account-Bundle für diesen Konzern existieren, müsste es in der Oberfläche verbunden werden.
- **Zielsystem-Sizing:** Die genaue Dimensionierung der Ziel-Cloud-Instanz (SAP Cloud ERP Private) erfordert die Vorab-Auswertung des SAP Readiness Checks (`portfolio/sap:items/rise-path`).

---

### 8. Nur intern

*(Keine vertraulichen Einschränkungen: Alle herangezogenen Konzepte haben die Klassifizierung `sensitivity: internal` bzw. `public`, keine `confidential`-Konzepte).*

---

### 9. Quellen

Genutzte Bundles: **3** (`portfolio/sap`, `portfolio/operations`, `portfolio/commercial-models`)

- **portfolio/sap:**
  - `portfolio/sap:items/rise-path`
  - `portfolio/sap:items/rise-path-use-cases`
  - `portfolio/sap:items/clean-core`
  - `portfolio/sap:overview/portfolio-overview`
  - `portfolio/sap:references/rise-path-consumer-goods-ecc-consolidation`
  - `portfolio/sap:references/clean-core-chemicals-custom-code-reduction`
- **portfolio/operations:**
  - `portfolio/operations:items/app-run`
  - `portfolio/operations:items/app-run-service-levels`
  - `portfolio/operations:items/app-run-use-cases`
  - `portfolio/operations:overview/portfolio-overview`
  - `portfolio/operations:overview/delivery-network`
  - `portfolio/operations:references/app-run-chemicals-sap-ams`
- **portfolio/commercial-models:**
  - `portfolio/commercial-models:items/fixed-scope`
  - `portfolio/commercial-models:overview/commercial-principles`
  - `portfolio/commercial-models:overview/portfolio-overview`

--- stderr ---
[0m
> build · google/gemini-3.8-flash
[0m
[0m→ [0mSkill "bundles-kombinieren"
[0m⚙ [0mbundles_read_input Unknown
[0m⚙ [0mbundles_list_bundles Unknown
[0m⚙ [0mbundles_suggest_bundles {"topic":"consumer goods three ECC systems S/4HANA"}
[0m⚙ [0mbundles_list_concepts {"bundle":"portfolio/sap"}
[0m⚙ [0mbundles_list_concepts {"bundle":"portfolio/operations"}
[0m⚙ [0mbundles_list_concepts {"bundle":"portfolio/commercial-models"}
[0m⚙ [0mbundles_open_concept {"concept_id":"portfolio/sap:items/rise-path"}
[0m⚙ [0mbundles_open_concept {"concept_id":"portfolio/sap:items/rise-path-use-cases"}
[0m⚙ [0mbundles_open_concept {"concept_id":"portfolio/sap:references/rise-path-consumer-goods-ecc-consolidation"}
[0m⚙ [0mbundles_open_concept {"concept_id":"portfolio/sap:items/clean-core"}
[0m⚙ [0mbundles_open_concept {"concept_id":"portfolio/operations:items/app-run"}
[0m⚙ [0mbundles_open_concept {"concept_id":"portfolio/operations:items/app-run-service-levels"}
[0m⚙ [0mbundles_open_concept {"concept_id":"portfolio/operations:items/app-run-use-cases"}
[0m⚙ [0mbundles_open_concept {"concept_id":"portfolio/commercial-models:items/fixed-scope"}
[0m⚙ [0mbundles_open_concept {"concept_id":"portfolio/commercial-models:overview/commercial-principles"}
[0m⚙ [0mbundles_open_concept {"concept_id":"portfolio/operations:overview/delivery-network"}
[0m⚙ [0mbundles_search {"bundle":"portfolio/sap","query":"maintenance deadline ECC"}
[0m⚙ [0mbundles_search {"bundle":"portfolio/operations","query":"SAP 24/7 operations"}
[0m⚙ [0mbundles_open_concept {"concept_id":"portfolio/operations:references/app-run-chemicals-sap-ams"}
[0m⚙ [0mbundles_open_concept {"concept_id":"portfolio/sap:references/clean-core-chemicals-custom-code-reduction"}
[0m⚙ [0mbundles_open_concept {"concept_id":"portfolio/sap:overview/portfolio-overview"}
[0m⚙ [0mbundles_open_concept {"concept_id":"portfolio/operations:overview/portfolio-overview"}
[0m⚙ [0mbundles_open_concept {"concept_id":"portfolio/commercial-models:overview/portfolio-overview"}
