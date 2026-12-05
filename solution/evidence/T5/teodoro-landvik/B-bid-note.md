# NUR INTERN – nicht an den Kunden

## Bid Note FS-IT-2026-117: Ferrostahl Group – SAP Core Completion (Lot A, B, C)

---

### 1. Empfehlung in drei Sätzen
1. Wir empfehlen ein entschiedenes Bieten auf alle drei Lose (A: HANA Completion, B: Run on HANA, C: Path beyond HANA), da 3C durch den Zuschlag der IT-Re-Ausschreibung 2026 und den anstehenden Betriebsübergang Anfang 2027 über eine konkurrenzlose Startposition und tiefes Prozesswissen bei Ferrostahl verfügt `[8]`, `[9]`.
2. Kommerziell differenzieren wir uns durch eine mutige Kombination aus meilensteinbasiertem Festpreis (`3C.FixedScope`) und einem spürbaren Ergebnisrisiko (`3C.OutcomeShare`: 25 % der Lot-A-Vergütung im Risiko auf R1, R3, R4, R5), womit wir das Kundenvertrauen nach dem ersten gescheiterten Migrationsversuch der Alt-Dienstleister vollständig zurückgewinnen `[27]`, `[30]`.
3. Technische und operative Risiken sichern wir durch unsere standardisierten Factory-Assets (`3C.CleanCore`, `3C.RISEPath`, `3C.AppRun`) und drei verbindliche Generalproben ab, während wir die Abweichung beim geforderten Run-SLA (2h Restore / 99,95 % Verfügbarkeit) transparent über ein kalkuliertes High-Availability-Premium-Paket lösen `[11]`, `[16]`, `[21]`, `[22]`.

---

### 2. Was wir über den Kunden wissen (über die Ausschreibung hinaus)
- **Unternehmensprofil & Eigentümerstruktur:** Ferrostahl ist ein traditionsreiches Familienunternehmen in 4. Generation, gegründet 1919 in Stuttgart. Mit einem Jahresumsatz von 9,6 Mrd. EUR (GJ 2025) und rund 29.500 Beschäftigten an 52 Standorten in 21 Ländern zählt das Unternehmen zu den bedeutendsten Stahl- und Werkstoffverarbeitern Europas `[1]`.
- **Geschäftsmodell & Kundenintegration:** Das Unternehmen gliedert sich in die Segmente *Steel Products*, *Automotive Components* (Ferrostahl Components) und *Metal Services*. Die Produktion von Präzisionskomponenten erfolgt hochgradig Just-in-Time für globale Automobil-OEMs und Tier-1-Zulieferer `[1]`, `[2]`. Unterbrechungen der Fertigungs- und Auslieferkette führen unmittelbar zu Bandstillständen bei Kunden und existenzbedrohenden Regressansprüchen `[2]`.
- **Strategische Gesamtinitiativen:** Neben der IT-Modernisierung treibt Ferrostahl das konzernweite „Green Steel“-Programm voran, das die Transformation zu CO2-armer Stahlproduktion über Elektrolichtbogenöfen und Schrotteinsatz steuert `[3]`, `[9]`. Dies unterstreicht den hohen Stellenwert verlässlicher Daten- und IT-Plattformen `[3]`.
- **Systemlandschaft & technische Historie:**
  - *LogiCore (SAP ERP):* Seit 2001 (25 Jahre) in Betrieb, deckt Logistik, Vertrieb, Produktionsplanung und Finanzen auf einer Oracle-Datenbank ab `[4]`. Eine separate HANA-Testinstanz mit 512 GB RAM existiert bereits seit 2025 `[4]`.
  - *SEQ-Master (Fertigungs-Sequenzer):* Seit 2003 im Einsatz; läuft auf Delphi und Btrieve-Datenbank auf einem physischen Server im Rechenzentrum Stuttgart. Steuert die SPS-Anlagen der Fertigungslinien über proprietäre Protokolle und tauscht alle 15 Sekunden Steuerdateien mit SAP aus `[5]`.
  - *PI/PO & EDI:* Seit 2012 bindet SAP PI/PO über IDocs und OFTP2/AS2 die OEM-Kunden an. Kundenspezifische Z-Segmente existieren für mindestens zwei Großkunden `[6]`.
- **IT-Strategie & Sicherheitsvorgaben:** Die IT-Leitung verfolgt eine strikte Null-Experimente-Doktrin im Produktionsumfeld `[7]`. Zudem steht ein TISAX-Re-Audit bevor, das zwingend die vollständige Trennung von Office- und Produktionsnetzwerken (VLANs/Firewalls) erfordert `[3]`, `[7]`, `[9]`.
- **Bestehende Beziehung zu 3C:** 3C hat 2026 die Ausschreibung für den gesamten IT- und SAP-Betrieb gewonnen. Der finale Cut-over vom bisherigen Dienstleister auf 3C ist für Anfang 2027 terminiert `[8]`, `[9]`.

---

### 3. Kommerzielle Herleitung

#### 3.1 Modell und Struktur
- **Lot A (HANA Completion):** `3C.FixedScope` (`[27]`, Reifegrad 10/10, Owner: Oliver Brennan) kombiniert mit `3C.OutcomeShare` (`[30]`, Reifegrad 5/10, Owner: Felix Ostermann).
  - Verbindlicher Meilenstein-Festpreis mit klaren Abnahmekriterien je Phase `[27]`.
  - Einmaliges, faktenbasiertes Re-baselining Gate an Tag 12 (Gate 1) nach Vorlage der automatisierten Baseline `[27]`.
  - Ergebnisrisiko: 25 % der Gesamtsumme von Lot A stehen im Malus-Risiko (Kundenanforderung verlangte mindestens 20 %) `[30]`.
- **Lot B (Run on HANA):** `3C.AppRun` (`[21]`, Reifegrad 10/10, Owner: Vikram Choudhary) als mehrjähriger Application Management Service mit festem monatlichem Grundpreis, Ticketvolumen-Korridoren und jährlichen Produktivitätsverpflichtungen `[21]`, `[23]`.
- **Lot C (Path beyond HANA):** Festpreis-Beratungspaket für S/4HANA Readiness Assessment & Clean Core Roadmap unter `3C.RISEPath` `[16]`.

#### 3.2 Tagessätze, Standortmix und Preiskalkulation
Gemäß den verbindlichen kaufmännischen Grundsätzen von 3C (`portfolio/commercial-models:overview/commercial-principles` `[25]`):
- **Gültige Tagessatzspannen:**
  - Offshore (Pune): 300–450 EUR/Tag
  - Nearshore (Kraków): 500–750 EUR/Tag
  - Onshore Berater (DE): 900–1.250 EUR/Tag
  - Onshore Senior / Lead / Architekt (DE): 1.250–1.800 EUR/Tag
  - Blended Team Rate Spanne: 650–1.050 EUR/Tag
- **Standort- und Rollenmix:**
  - 40 % Onshore (Projektleitung, Solution Lead Architect, Cut-over Lead, Test Lead, Integration Lead)
  - 40 % Nearshore (ABAP- und CDS-Entwickler, Migration Factory Spezialisten)
  - 20 % Offshore (Automatisierte Testdurchführung, Job- und Schnittstellenüberwachung)
  - *Resultierender Blended Day Rate:* **850 EUR/Tag** (liegt exakt im zulässigen Band von 650–1.050 EUR/Tag) `[25]`.

#### 3.3 Detaillierte Angebotskalkulation
- **Lot A: HANA Completion (Februar bis Juni 2027, 5 Monate Projektlaufzeit):**
  - Kalkulierter Gesamtaufwand: ca. 1.400 Personentage (~13 FTE).
  - Basisaufwand: 1.400 PT × 850 EUR = 1.190.000 EUR.
  - Risikozuschlag (8–15 % laut `3C.FixedScope` `[28]`): 12 % = 142.800 EUR.
  - **Festpreis Lot A:** **1.332.800 EUR netto**.
  - **Darin At-Risk-Anteil (25 % Outcome-Share):** **333.200 EUR**.
- **Lot B: Run on HANA (12 Monate Betrieb ab Juli/Oktober 2027):**
  - AppRun Standard Service-Paket (Basis, Jobs, AMS, Monitoring): 45.000 EUR / Monat (540.000 EUR / Jahr).
  - High-Availability Premium SLA Add-on (2h P1-Restore, 99,95 % Verfügbarkeit, Chemnitz Standby-Bereitschaft): 15.000 EUR / Monat (180.000 EUR / Jahr) `[22]`.
  - **Gesamtpreis Lot B (Jahr 1):** **720.000 EUR netto** (60.000 EUR / Monat).
- **Lot C: Path beyond HANA (S/4HANA Readiness Assessment & Target Architecture):**
  - Aufwand: ca. 150 Personentage.
  - **Festpreis Lot C:** **125.000 EUR netto**.
- **Total Contract Value (TCV, über 1 Jahr Betrieb):** **2.177.800 EUR netto** (~2,18 Mio. EUR).

#### 3.4 Deal Governance und Freigabestufen
Gemäß den Governance-Regeln von 3C (`portfolio/commercial-models:overview/commercial-principles` `[26]`):
- Der Gesamtauftragswert (TCV) liegt mit 2,18 Mio. EUR über der Prüfschwelle von 1,0 Mio. EUR und unter der Schwelle von 5,0 Mio. EUR.
- **Freigabestufe:** Die kommerzielle Freigabe obliegt dem **Deal Desk Lead** (`Beatrice Whitmore` `[38]`).
- **Sonderbedingungen:** Da das Angebot ein ergebnisabhängiges Vergütungsmodell (`3C.OutcomeShare` mit 25 % Fee at Risk) und eine Abweichung von den Standard-SLAs beinhaltet, sind laut 3C-Grundsätzen zusätzlich zwingende **Freigaben von Legal (Rechtsabteilung) und Finance (Finanzvorstand/Controlling)** einzuholen `[26]`.

#### 3.5 Herleitung der mutigen Zusagen aus A
1. **Zusage 1: Baseline in 12 Arbeitstagen (100 % der 40 CDS-Views, 100 % Custom Objects):**
   - *Herleitung:* Die Code Factory Accelerators von `3C.CleanCore` `[11]`, `[12]` analysieren Z-Objekte automatisiert über ABAP Test Cockpit und Nutzungsdaten (bereits über 1,2 Mio. Z-Objekte analysiert `[12]`).
   - *Puffer:* 3 Tage Puffer gegenüber der RfP-Vorgabe (15 Arbeitstage); 5 % Abdeckungspuffer gegenüber den geforderten 95 %.
   - *Konsequenz bei Verfehlen:* 5 % Malus auf Lot A (66.640 EUR) sowie kostenfreie Nacharbeit durch 3C.
   - *Nötige Freigabe:* Deal Desk Lead & Finance Sign-off `[26]`.
2. **Zusage 2: Cut-over Downtime max. 3,5 Stunden, Fallback <= 90 Minuten:**
   - *Herleitung:* Basiert auf der industrialisierten Cut-over-Methodik von `3C.RISEPath` `[16]`, `[17]` und `3C.MigrationFactory` `[20]`. Drei vollständige Generalproben reduzieren Überraschungen auf null, wie im Pharma-Projekt nachgewiesen `[19]`.
   - *Puffer:* 30 Minuten Puffer gegenüber Kundenlimit (4,0h Downtime); 30 Minuten Puffer gegenüber Fallback-Limit (2,0h).
   - *Konsequenz bei Verfehlen:* 10 % Malus auf Lot A (133.280 EUR).
   - *Nötige Freigabe:* Deal Desk Lead & Finance Sign-off `[26]`.
3. **Zusage 3: Null Schnittstellen-Störungen (0 verlorene IDocs, 0 Bandstillstände):**
   - *Herleitung:* Resultiert aus den proaktiven Schnittstellen-Runbooks und Queue-Monitorings von `3C.AppRun`, die bei einem Pharma-Kunden Schnittstellen-Incidents um 52 % senkten `[24]`.
   - *Puffer:* 100 % Code-Freeze auf Schnittstellen während des Cut-overs („do not touch what works“).
   - *Konsequenz bei Verfehlen:* 10 % Malus auf Lot A (133.280 EUR).
   - *Nötige Freigabe:* Deal Desk Lead & Finance Sign-off `[26]`.

---

### 4. Risiken für 3C (Top 5) mit Gegenmaßnahmen
1. **Risiko 1: Hohe Dunkelziffer fehlerhafter CDS-Views und unvollständiger Dokumentation des Altdienstleisters.**
   - *Gegenmaßnahme:* Nutzung des vertraglichen Re-baselining Gates 1 an Tag 12 `[27]`. Sollte die automatisierte Analyse zeigen, dass mehr als 30 % der CDS-Views komplett neu geschrieben werden müssen (Rebuild statt Repair), greift die vorab vereinbarte Korridoranpassung der Kapazitäten `[27]`.
2. **Risiko 2: Terminkollision mit dem laufenden Betriebsübergang (Cut-over auf 3C) Anfang 2027.**
   - *Gegenmaßnahme:* Phasenabgrenzung: Phase 1 der HANA-Migration (Februar 2027) agiert rein lesend und analysierend. Produktive Transporte oder Landschaftsänderungen werden erst nach formeller Abnahme des operativen Providerwechsels freigegeben `[7]`, `[8]`.
3. **Risiko 3: Haftungsrisiko bei SEQ-Master-Ausfall und OEM-Produktionsstopps.**
   - *Gegenmaßnahme:* Vertragliche Festschreibung, dass SEQ-Master nicht Gegenstand von Code-Änderungen ist `[5]`. Vollständige Protokollierung aller Dateiübergaben über Prüfsummen vor und nach der Datenbankmigration `[5]`.
4. **Risiko 4: Nichteinhaltung des ambitionierten 2-Stunden-Restore-Ziels bei P1 im Betrieb (Lot B).**
   - *Gegenmaßnahme:* Positionierung des 2h-Restores als Premium-SLA mit dedizierter Rufbereitschaft von Senior-Basis-Experten und Nutzung der Chemnitz-Standby-Replikation `[22]`. Standard-SLA (4h Restore) bleibt als vertragliche Baseline bestehen `[22]`.
5. **Risiko 5: Wissensabfluss und Schlüsselpersonenrisiko während der 5-monatigen Umsetzungsphase.**
   - *Gegenmaßnahme:* Strikte Umsetzung des 2-in-a-Box-Prinzips (zwei Senior-Experten je Disziplin) ab Monat 2 und Live-Schaltung des RAG-basierten Wissensassistenten (`3C.KnowledgeCore`) ab Tag 30 `[34]`.

---

### 5. Nicht an den Kunden (bewusst in A zurückgehalten)
| Fakt / Information | Quelle | Grund der Zurückhaltung |
|---|---|---|
| Interne Tagessatzspannen (Offshore 300–450 €, Nearshore 500–750 €, Onshore bis 1.800 €) | `portfolio/commercial-models:overview/commercial-principles` `[25]` | Interne Kalkulationsgrundlage und vertrauliche Marge von 3C. Dem Kunden wird nur die Blended Day Rate (850 €) offengelegt. |
| Interne Deal-Desk-Schwellenwerte und Freigabestufen | `portfolio/commercial-models:overview/commercial-principles` `[26]` | Rein interne Governance; schwächt bei Offenlegung die Verhandlungsposition von 3C. |
| Risikocontingency in Höhe von 12 % (142.800 €) im Festpreis | `portfolio/commercial-models:items/fixed-scope` `[28]` | Interne Risikoabsicherung; Kunde kauft den Festpreis als Gesamtergebnis. |
| Reifegradbewertung von `3C.OutcomeShare` (5/10) | `portfolio/commercial-models:items/outcome-share` `[30]` | Interne Portfoliometriken verunsichern den Kunden; stattdessen untermauern wir die Reife mit realen Referenzen `[32]`. |
| Reifegrade von `3C.CleanCore` (8/10) und `3C.TrustLayer` (7/10) | `portfolio/sap:items/clean-core` `[11]`, `portfolio/ai:items/trust-layer` `[33]` | Interne Entwicklungsmetriken, die nicht für den Kunden bestimmt sind. |
| Details aus vertraulichen Account-Interviewprotokollen (`q...`) | `account/ferrostahl:...` | Datenschutz und Compliance; Zugriffsbeschränkungen der angemeldeten Persona. |

---

### 6. Lücken und Ansprechpartner

#### Dokumentationslücken in den verbundenen Bundles:
1. **Fehlermuster der 40 CDS-Views:** Der konkrete fehlerhafte Quellcode der bestehenden 40 CDS-Views ist in den Bundles nicht hinterlegt (im RfP als ungesicherter Altstand beschrieben). Dies wird durch das 12-Tage-Baseline-Assessment gelöst.
2. **Chemnitz Standby-Konfiguration:** Die genauen Netzwerkbandbreiten und Replikationslatenzen zwischen Stuttgart und Chemnitz sind in den freigegebenen Konzepten nicht im Detail hinterlegt.
3. **Z-Tabellen-Inventar:** Die vollständige Liste aller betroffenen Z-Tabellen mit personenbezogenen Daten für das DSGVO-Löschkonzept ist in den für diese Persona zugänglichen Konzepten nicht im Einzelnen aufgeführt.

#### Zu konsultierende interne Offering Owner bei 3C:
- **Franziska Lechner** (Offering Owner `3C.CleanCore`, Portfolio 3C.SAP `[11]`, `[36]`): Abstimmung der Code Factory Regelsätze für die CDS-Reparatur.
- **Emeka Oyelaran** (Offering Owner `3C.RISEPath`, Portfolio 3C.SAP `[16]`, `[36]`): Freigabe des Cut-over-Rehearsal-Konzepts und der Tricentis Tosca Testarchitektur.
- **Vikram Choudhary** (Offering Owner `3C.AppRun`, Portfolio 3C.Operations `[21]`, `[37]`): Freigabe der Service-Transition und der High-Availability Premium SLA Parameter.
- **Felix Ostermann** (Offering Owner `3C.OutcomeShare`, Portfolio 3C.Commercial `[30]`, `[38]`): Vertragsjuristische Ausgestaltung der 25 % Malus-Klausel.
- **Oliver Brennan** (Offering Owner `3C.FixedScope`, Portfolio 3C.Commercial `[27]`, `[38]`): Freigabe der Meilensteinstruktur und der Risikokalkulation.
- **Beatrice Whitmore** (Portfolio Lead 3C.Commercial `[38]`): Kaufmännische Deal-Desk-Freigabe für TCV > 1 Mio. EUR.
