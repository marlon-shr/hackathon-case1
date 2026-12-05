**Frage:** A global consumer goods group runs three ECC systems, must be on S/4HANA before its maintenance deadline, wants predictable cost, and needs 24/7 operations afterwards. Which services should we offer, and how should we combine them?

---

**Kurzfassung:** Empfehlung ist eine dreiteilige Kombination: 3C.RISEPath für die Migration auf S/4HANA on RISE, Festpreis über 3C.FixedScope pro Migrationswelle, danach 3C.AppRun für den Applikationsbetrieb. Für 24/7 reicht AppRun allein nicht: Dessen Service Hours gelten nur für P1 rund um die Uhr. Für durchgehenden Betrieb braucht es 3C.ManagedCloud oder eine ausdrückliche Zusage für 24/7 bei allen Prioritäten, und das ist nicht dokumentiert. Die Frist (ECC-Wartung endet 2027) ist der größte Risikofaktor.

**Anforderungen**

| ID | Anforderung | Pflicht/gewünscht | Leistung | Beleg | Lücke/Risiko |
|---|---|---|---|---|---|
| A1 | Drei ECC auf S/4HANA vor Wartungsende | Pflicht | 3C.RISEPath (Assessment, Bluefield/Brownfield, Waves) | `portfolio/sap:items/rise-path` | Wartungsende 2027, Zeitplan knapp; Dauer für RISE-Onboarding nicht dokumentiert |
| A2 | Planbare Kosten | gewünscht | 3C.FixedScope für Migrationswellen, 3C.AppRun mit Mehrjahresvertrag | `portfolio/commercial-models:items/fixed-scope`, `portfolio/operations:items/app-run` | Festpreis nur für klar definierten Scope (Scope-Baseline nötig) |
| A3 | 24/7-Betrieb danach | Pflicht | 3C.AppRun, ergänzt um 3C.ManagedCloud für 24/7/365 | `portfolio/operations:items/app-run-service-levels`, `portfolio/operations:items/managed-cloud-service-levels` | AppRun: 24/7 nur für P1. Bei ManagedCloud ist die Anbindung an SAP RISE nicht belegt |
| A4 | Abgeleitet: Konsolidierung der drei Systeme in eine Vorlage | abgeleitet | RISEPath Multi-Instance-Consolidation | `portfolio/sap:items/rise-path-use-cases` | Ob Konsolidierung nötig ist, hängt vom Assessment ab |

**Belegt: Was die Bundles sagen**

- **3C.RISEPath** (Owner Emeka Oyelaran, Reifegrad 10/10, Status stable): ECC nach S/4HANA auf RISE mit Bluefield, Brownfield oder Greenfield, inklusive Infrastrukturwechsel auf SAP Cloud ERP Private. Festpreis für standardisierte Wellen, Time & Materials für Assessments und komplexe Datenbereinigung. `portfolio/sap:items/rise-path`
- **Vergleichbare Referenz (Konsumgüter):** Acht ECC-Systeme auf zwei S/4HANA-Systeme reduziert, sieben Brownfield-Wellen, letzte Welle auf RISE, keine ungeplanten Ausfälle in Saisonspitzen, Konzernreporting ab Tag 3 nach Abschluss. `portfolio/sap:references/rise-path-consumer-goods-ecc-consolidation`
- **Weitere Referenzen:** Vier ECC-Instanzen-Projekte (Automotive, Retail, Pharma). `portfolio/sap:references/rise-path-automotive-global-template`, `portfolio/sap:references/rise-path-retail-bluefield-waves`, `portfolio/sap:references/rise-path-pharma-validated-conversion`
- **3C.AppRun** (Owner Vikram Choudhary, Reifegrad 10/10): Application Management für SAP, mehrjährige Verträge, jährliche Produktivitätszusagen, Übergabe nach Hypercare. `portfolio/operations:items/app-run`
  - Service Levels: P1 15 min Reaktion, 4 h Wiederherstellung, 24/7. P2 und P3 nur mit lokalen Geschäftszeiten und Follow-the-sun. Verfügbarkeitsziel 99,9 % pro Monat. `portfolio/operations:items/app-run-service-levels`
- **3C.ManagedCloud:** 24/7/365 für alle Prioritäten, P1 15 min / 4 h, P2 30 min / 8 h, Verfügbarkeit 99,95 % pro Monat. `portfolio/operations:items/managed-cloud-service-levels`. Der Reifegrad wurde nicht geprüft.
- **3C.FixedScope** (Owner Oliver Brennan, Reifegrad 10/10): Festpreis mit Meilensteinen, Risiko-Puffer 8–15 %, Änderungsprozess, Laufzeit bis 36 Monate. Voraussetzung für RISEPath: unterschriebene Scope-Baseline und Systeminventar. `portfolio/commercial-models:items/fixed-scope`
- **3C.PayPerUse** (Reifegrad 8/10): verbrauchsabhängig, mit Mindestabnahme 70–80 % des Verbrauchs. Dadurch weniger planbar. `portfolio/commercial-models:items/pay-per-use`
- **Kommerzielle Leitplanken:** Stundensätze, Deal Desk ab 1 Mio. EUR TCV, Freigabestufen Deal Desk Lead bis 5 Mio., Commercial Board bis 25 Mio., darüber Executive Committee. `portfolio/commercial-models:overview/commercial-principles`

**Unsere Empfehlung**

1. **Phase 0, Assessment (T&M):** RISEPath-Readiness-Check und Custom-Code-Analyse, Entscheidung Bluefield oder Brownfield. Ergebnis ist die Scope-Baseline. Die Systeminventur liefert die Grundlage für das Festpreisangebot.
2. **Phase 1, Migration (Festpreis je Welle):** RISEPath mit FixedScope. Meilenstein-Abnahme pro Welle, Cutover außerhalb der Saisonspitzen. Die Konsumgüter-Referenz zeigt das Muster.
3. **Phase 2, Übergabe:** Hypercare und Stabilisierung, danach AppRun für Application Management, mit Mehrjahresvertrag und jährlichen Verbesserungszielen.
4. **Betrieb 24/7:** AppRun für den Applikationsbetrieb und ManagedCloud für die 24/7-Plattform. Alternativ AppRun mit einer Zusage für 24/7 bei P2 und P3. Letzteres ist nicht dokumentiert und müsste als Sonderlösung geprüft werden.
5. **Kosten:** Festpreis für Migration und Mehrjahres-Servicevertrag für den Betrieb ergeben planbare Kosten. PayPerUse nur für variable Komponenten (z. B. Spitzen), nicht als Basis.
6. **Kommerz:** Das Auftragsvolumen bestimmt die Freigabestufe. Bei mehreren Milliarden ist das Executive Committee zuständig. Eine konkrete Kalkulation ist nicht möglich, weil keine Kundendaten vorliegen.

**Risiken und Gegenmaßnahmen**

1. **Zeit bis 2027:** Früh mit dem Assessment starten und einen Festpreis-Scope fixieren. (`portfolio/sap:items/rise-path`)
2. **Fehlende Scope-Baseline blockiert Festpreis:** Systeminventar und Scope-Baseline zuerst. (`portfolio/commercial-models:items/fixed-scope`)
3. **24/7-Lücke:** AppRun und ManagedCloud kombinieren oder die 24/7-Zusage für P2/P3 prüfen. (`portfolio/operations:items/app-run-service-levels`)
4. **Unplanbare Verbrauchskosten:** PayPerUse nur für variable Teile mit Mindestabnahme. (`portfolio/commercial-models:items/pay-per-use`)
5. **Saisonale Cutovers:** Cutover-Fenster vor den Spitzen planen. (`portfolio/sap:references/rise-path-consumer-goods-ecc-consolidation`)

**Lücken und fehlende Bundles**

- Keine Dokumentation zur Dauer des RISE-Onboardings und zur Gesamtlaufzeit eines Projekts mit drei Systemen.
- Keine Belege, ob 3C.ManagedCloud SAP-RISE-Umgebungen betreibt. Dafür fehlt die Verbindung zu SAP-Plattformdokumentation.
- Für Hosting außerhalb von RISE wäre das Bundle `portfolio/cloud` relevant (bisher nicht verbunden). Dort liegen auch MigrationFactory und LandingZone, die FixedScope als Voraussetzung nennt.
- Kundenspezifische Bundles fehlen. Ein Account-Bundle des Kunden würde Aussagen zur IT-Landschaft ermöglichen.

**Quellen**

- `portfolio/sap`: `items/rise-path`, `items/rise-path-use-cases`, `references/rise-path-consumer-goods-ecc-consolidation`
- `portfolio/operations`: `items/app-run`, `items/app-run-service-levels`, `items/managed-cloud-service-levels`
- `portfolio/commercial-models`: `items/fixed-scope`, `items/pay-per-use`, `overview/commercial-principles`

Genutzte Bundles: 3 (portfolio/sap, portfolio/operations, portfolio/commercial-models). Nicht genutzt, weil nicht verbunden: portfolio/cloud.

--- stderr ---
[0m
> build · anthropic/claude-haiku-5.5
[0m
[0m→ [0mSkill "bundles-kombinieren"
[0m⚙ [0mbundles_list_bundles Unknown
[0m⚙ [0mbundles_suggest_bundles {"topic":"SAP ECC to S/4HANA migration, managed services 24/7 operations, predictable cost"}
[0m⚙ [0mbundles_search {"query":"application management 24/7 service levels","limit":8}
[0m⚙ [0mbundles_search {"query":"RISE S/4HANA migration ECC","limit":8}
[0m⚙ [0mbundles_search {"query":"fixed price predictable cost managed service","limit":8}
[0m⚙ [0mbundles_search {"query":"multiple ECC systems global consolidation","limit":8}
[0m⚙ [0mbundles_open_concept {"concept_id":"portfolio/sap:items/rise-path"}
[0m⚙ [0mbundles_open_concept {"concept_id":"portfolio/operations:items/app-run"}
[0m⚙ [0mbundles_open_concept {"concept_id":"portfolio/sap:references/rise-path-consumer-goods-ecc-consolidation"}
[0m⚙ [0mbundles_open_concept {"concept_id":"portfolio/operations:items/app-run-service-levels"}
[0m⚙ [0mbundles_open_concept {"concept_id":"portfolio/commercial-models:items/fixed-scope"}
[0m⚙ [0mbundles_open_concept {"concept_id":"portfolio/commercial-models:items/pay-per-use"}
[0m⚙ [0mbundles_open_concept {"concept_id":"portfolio/operations:items/managed-cloud-service-levels"}
[0m⚙ [0mbundles_open_concept {"concept_id":"portfolio/commercial-models:overview/commercial-principles"}
[0m⚙ [0mbundles_open_concept {"concept_id":"portfolio/sap:items/rise-path-use-cases"}
[0m⚙ [0mbundles_search {"limit":5,"query":"3C.ManagedCloud RISE hosting operations"}
