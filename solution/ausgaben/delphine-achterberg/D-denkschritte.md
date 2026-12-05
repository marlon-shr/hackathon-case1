# D · Denkschritte – Ferrostahl, RFP FS-IT-2026-117

## 1. Auftrag und Eingabe

- Auftrag: Angebot für die Ausschreibung „SAP Core Completion“ (Ferrostahl Group) mit Lot A (HANA-Abschluss), Lot B (Betrieb) und Lot C (Pfad nach HANA), Dateien A bis D.
- Eingabe: `challenge/ferrostahl-rfp.md`, nur diese Datei gelesen.
- Genutzte Bundles (5): `account/ferrostahl` (Kundenwissen, inkl. confidential), `portfolio/sap`, `portfolio/operations`, `portfolio/commercial-models`, `portfolio/ai`.
- Verbunden, nicht benötigt: `portfolio/cloud`.
- Nicht verbunden und nicht benötigt: `account/alutech`, `portfolio/robotics`, `portfolio/web`.
- Fehlendes Bundle: kein Bundle fehlt für die Antwort. Lücken sind inhaltlich (siehe 6), nicht durch fehlende Bundles.

## 2. Anforderungen

| ID | Anforderung (Kurzform) | Kategorie | Pflicht/gewünscht |
|---|---|---|---|
| R1 | Verifizierte Baseline aller 40 CDS-Views und Custom-Objekte in 15 Arbeitstagen | Technik/Integration | Pflicht |
| R2 | Automatisierte Regression für sechs kritische Prozesse, ≥90 % Abdeckung | Service-Level/Betrieb | Pflicht |
| R3 | Cut-over max. 4 h, Rückweg nach Oracle in 2 h, mind. 3 Dress Rehearsals | Umfang/Termin | Pflicht |
| R4 | SEQ-Master und IDoc-Flüsse stabil, 0 verlorene oder doppelte IDocs | Technik/Integration | Pflicht |
| R5 | Wissenskontinuität, zwei benannte Personen pro kritischem Bereich bis Monat 3, Wissensdatenbank | Wissen/Personal | Pflicht |
| R6 | Festpreis Lot A, bindend, Meilensteine, ein Re-Baselining-Gate | Kommerz/Vertrag | Pflicht |
| R7 | ≥ 20 % der Lot-A-Gebühr at risk auf R1, R3, R4 | Kommerz/Vertrag | Pflicht |
| R8 | AV-Vertrag vor Datenzugriff, TISAX-konforme Zugriffe, keine Produktivdaten in öffentlichen KI-Diensten | Compliance/Sicherheit | Pflicht |
| R9 | KI-Einsatz offenlegen, Ertragsgewinn belegen, menschliche Freigabe | Compliance/Sicherheit | Pflicht |
| R10 | Betrieb: P1-Reaktion 15 Min., Wiederherstellung 2 h, Verfügbarkeit ≥ 99,95 % | Service-Level/Betrieb | Pflicht (Lot B) |
| R11 | HANA produktiv bis 2027-06-30, Hypercare bis 2027-09-30 | Termin | Pflicht |
| C1 | Preis je Lot, aufgeteilt nach Phasen und Meilensteinen, mit Tagessätzen und Standortmix | Kommerz | Pflicht |
| C2 | Vertragsmodell je Lot mit Begründung | Kommerz | Pflicht |
| C3 | Zahlungsbedingungen und Indexierung wie Rahmenvertrag | Kommerz | Pflicht |
| F1–F8 | Management Summary, Bold Commitment, Ansatz je Lot, Compliance-Matrix, Team/Wissenskonzept, ≥3 Referenzen, Abweichungstabelle, Top-5-Risiken | Form | Pflicht |
| Impl. 1 | Lot C: Entscheidungsgrundlage für S/4HANA-Konvertierung ab 2028 (abgeleitet aus Lot-Beschreibung) | Umfang | gewünscht (bewertet) |
| Impl. 2 | Fehlende Q&A-Antworten: Frist 2026-12-04 ist vorbei (abgeleitet aus Kopfzeile) | Form | abgeleitet |
| Impl. 3 | Kundenlage: Ferrostahl hat Wissens- und Personalabhängigkeiten, SEQ-Master-Risiko (abgeleitet aus Bundles) | Wissen/Personal | abgeleitet |

## 3. Von der Anforderung zur Antwort

| Anforderung | Suchen | geöffnete Konzepte | Entscheidung | Begründung |
|---|---|---|---|---|
| R1 Baseline | „CDS views custom code classification“, „HANA migration“ | `sap-hana-migration`, `hana-migration-status-and-cds-views`, `cds-views`, `clean-core`, `clean-core-chemicals` | Teilweise erfüllt, Phase 0 in 15 AT, Methode aus CleanCore | Methode belegt für Custom Code, nicht für CDS [42]; Status der Views ist ungeklärt [6][8] |
| R2 Regression | „regression test automation SAP“ | `rise-path-retail-bluefield-waves`, `rise-path-pharma`, `qm-handbook` | Teilweise erfüllt | Automatisierte Regression belegt [44][43]; 90 %-Zahl nicht belegt; QM 3.1 [35] |
| R3 Cut-over | „Cutover downtime“ (über Referenzen) | `rise-path-pharma`, `rise-path-retail` | Abweichung bei 4 h | Referenzen 30 h je Welle [44]; 3 Dress Rehearsals belegt [43] |
| R4 Interfaces | „IDoc interface middleware stable regression“ | `stable-idoc-interface`, `interface-change-coordination` (conf.) | Teilweise, Change-Governance | Anforderung belegt [26]; Change-Koordination [27] nur intern |
| R5 Wissen | „knowledge base two people key person handover“ | `sap-basis-knowledge-transfer`, `app-run-chemicals-sap-ams` | Teilweise, Namen am Kickoff | Wissensdatenbank und Playbook belegt [47]; benannte Personen nicht dokumentiert |
| R6 Festpreis | „fixed price outcome at risk“ | `fixed-scope`, `fixed-scope-automotive-erp-migration`, `fixed-scope-banking` | Abweichung: Cap nach Phase 0 | Risikoaufteilung und Referenzen belegt [50][51][52]; Preis ohne Baseline ist das Problem des laufenden Projekts [9][10] |
| R7 At risk | „fixed price outcome at risk“ | `fixed-scope` (Tooling Retention), `outcome-share` (Reifegrad 5) | Erfüllt über Retention | Retention-Rechnung im Tooling belegt [50]; Outcome-Modell zu unreif für Lot A [53] |
| R8 Sicherheit | „TISAX certification 3C …“ | `tisax-label-status` (conf.), `evaluation-harness` | Teilweise, Nachweis folgt | Keine 3C-Zertifizierung in den Bundles; Ferrostahl-TISAX-Lage nur intern [28]; AI-Leitplanken [56] |
| R9 KI | „human in the loop AI governance sign-off“, „productivity gain …“ | `trust-layer`, `evaluation-harness` | Teilweise | Governance und menschliche Freigabe belegt [55][56]; Produktivitätsgewinn nicht dokumentiert |
| R10 Betrieb | „SAP run service level P1 availability“ | `app-run-service-levels`, `managed-cloud-service-levels`, `app-run` | Abweichung bei Restore und Verfügbarkeit | AppRun: 15 Min./4 h/99,9 % [46]; 99,95 % nur ManagedCloud [48] |
| R11 Termin | `account/ferrostahl` Projektzeitraum | `sap-hana-migration` (conf.), `app-run` (Hypercare-Playbook) | Teilweise | Hypercare-Austrittskriterien belegt [45]; Termin-Machbarkeit nicht belegt |
| C1 Preis | „fixed price“ und Commercial Principles | `commercial-principles`, `fixed-scope`, `outcome-share` | Preis je Phase; Tagessätze nicht ausweisen | Tagessätze sind interne Rate Bands [54] und dürfen nicht in A |
| C2 Modell | „outcome“, „fixed price“ | `fixed-scope`, `app-run`, `outcome-share` | Lot A Festpreis, Lot B Service, Outcome optional | Modelle belegt [50][45][53] |
| C3 Zahlung | Commercial Principles | `commercial-principles` | Übernahme Standard | 30 Tage, Indexierung 2–5 % [54] |
| F6 Referenzen | Referenz-Suche je Lot | sechs Referenz-Konzepte | sechs anonymisierte Referenzen | [42][43][44][47][51][52] |
| Impl. 1 Lot C | „RISE ECC S/4“ | `rise-path` | Pfad-Assessment, Release-Frage offen | RISEPath belegt [40]; LogiCore-Release nicht dokumentiert |

## 4. Kombination

- **Lot A (HANA-Abschluss):** Phase 0 Baseline (CleanCore-Methode [41][42]) → Build und Test mit automatisierter Regression (RISE-Methode [43][44], QM 3.1 [35]) → Dress Rehearsals und Cut-over (Pharma-Referenz [43]) → Hypercare mit AppRun-Austrittskriterien [45]. Preis über FixedScope mit Meilensteinen und Retention [50].
- **Lot B (Betrieb):** AppRun-Servicedesk, 24/7 P1 [45][46], Knowledge-Base [47]. Verfügbarkeit 99,9 % als Standard; 99,95 % nur über ManagedCloud für die Hosting-Schicht [48].
- **Lot C (Pfad):** RISEPath-Assessment mit Bluefield, Brownfield oder Greenfield [40]. Die Release-Frage von LogiCore muss zuerst geklärt werden.
- **Abhängigkeiten:** Lot A-Phase 0 vor Preis-Cap. Der SEQ-Master-Zustand und die Wissensträger müssen vor dem Cut-over geklärt sein (nicht durch Konzepte belegt, nur intern [22][23]).
- **Reihenfolge:** Phase 0 (15 AT) → Gate (Preis, Machbarkeit R11) → Build → Rehearsals → Cut-over (Termin 2027-06-30) → Hypercare bis 2027-09-30.

## 5. Zugriff

- Alle Konzepte, die in A oder B zitiert werden, wurden mit `open_concept` geöffnet. Keine Aussage stützt sich nur auf einen Suchtreffer.
- Nicht gefunden / nicht dokumentiert, ohne Spekulation: 3C-Zertifizierung (TISAX, ISO 27001), Produktivitätsgewinn KI, LogiCore-Release, CDS-spezifische Baseline-Referenz, Pönale-Höhe, Namen des Teams, Tagessätze (absichtlich nicht ausgewiesen).
- Ein Bundle-Zugriff war nicht gesperrt. Es wurden keine Connect- oder Disconnect-Aufrufe ausgeführt.
- Widerspruch bei Quellen: Der Kunde nennt den Auftrag als Neuvergabe; die Konzepte zeigen ein laufendes 3C-Projekt zum selben Scope. Der Widerspruch ist in B und C markiert.
- Widerspruch beim SLA: Bestandsvertrag 99,5 % und P1 30 Min. gegenüber Ausschreibung 99,95 % und P1 15 Min. Markiert in B.
- Widerspruch beim Budget: Initiativen-Bewertung EUR 2,4 Mio. gegenüber 3C-Projektumsatz EUR 1,3 Mio. Ungeklärt, markiert in C.

## 6. Lücken und Annahmen

- **Annahme**: LogiCore-Release wird in Phase 0 bestätigt. Lot C ist bis dahin ein Option-Angebot ohne Festpreis.
- **Annahme**: Der Kunde akzeptiert einen Festpreis-Cap nach Phase 0, nicht bei Unterschrift. Lehnt er das ab, ist R6 nicht erfüllbar, und B empfiehlt keine Abgabe für Lot A.
- **Lücke**: 3C-Zertifizierungen (TISAX, ISO 27001) nicht in den Bundles. Vor Abgabe Nachweis einholen. Ohne Nachweis steht in A „folgt vor Vertragsschluss“.
- **Lücke**: Produktivitätsgewinn KI nicht belegt. A nennt keinen Wert.
- **Lücke**: Benannte Teams nicht dokumentiert. A verweist auf Kickoff.
- **Lücke**: Pönale-Höhe des Bestands-SLA nicht dokumentiert.
- **Lücke**: Zeitplan R11 nur indirekt gestützt.
- **Lücke**: Q&A-Frist ist abgelaufen. Lücken werden als Annahmen ausgewiesen, nicht als Antworten.
- **Keine Preise in A**: Beträge fehlen, weil die Schätzung nicht vorliegt. Die Herleitung steht in B.
