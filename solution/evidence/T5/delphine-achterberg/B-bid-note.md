NUR INTERN – nicht an den Kunden

# B · Interne Bid Note – RFP FS-IT-2026-117 (Ferrostahl, SAP Core Completion)

Stand: 5.12.2026 · Abgabe laut RFP: 18.12.2026, 12:00 CET · Fragefrist (4.12.) abgelaufen · Angebot in A, Belege in C.

## 1. Empfehlung in drei Sätzen

Bieten, aber nicht mit dem Modell, das im laufenden HANA-Projekt zu einer negativen Marge geführt hat: Lot A nur mit einem verifizierten Baseline-Gate (Phase 0, 15 Werktage) und einem Festpreis pro Meilenstein. Die Zusage für den Kunden sind 20 % der Lot-A-Vergütung at risk auf R1, R3 und R4 [1][3][7]. Die Freigabe für diese Konditionen (Deal Desk, Legal, Finance) ist vor Abgabe nötig, weil Festpreis-Gate und at-risk-Anteil vom Standard abweichen [6][8].

## 2. Was wir über den Kunden wissen

- **Laufendes Projekt ist identisch im Scope und rot.** 3C führt die HANA-Migration bereits als Festpreisprojekt: Status Rot, Marge −4 % (EUR −52k), effektiver Satz ca. EUR 722/Tag. Die Preisbasis ging von hoher Wiederverwendung bestehender Arbeit aus [38]. Die Ausschreibung betrifft also dieselbe Leistung. Die Angebotsannahmen dürfen die Fehlannahme nicht wiederholen.
- **Technischer Ist-Zustand.** Von 40 CDS-Views sind ca. 20 funktionsfähig, ca. 20 nicht; keine Tests, keine Dokumentation; der Status ist nur bei einer Person bekannt [39]. Die RFP bestätigt das indirekt: „The documentation describes the intended state“ (RFP §1). Die Behauptung, die Dokumentation sei belastbar, ist also falsch.
- **Vorgeschichte.** Das Vorgängerprojekt (ITSC Süd) gilt bei mehreren Interviewpartnern als gescheitert; die Arbeit wurde ohne ordentliche Übergabe abgebrochen [40]. Kein Plan B für den Wechsel zu 3C [46]. Das Vertrauen des Kunden in die Umsetzung ist entsprechend gering.
- **Budget und Einkauf.** HANA-Budget EUR 2,4 Mio., nur als Festpreis genehmigt; Einkauf verlangt Kostengarantie. Transition EUR 4,2 Mio., kein Kostenüberlauf akzeptiert [44]. Geschäftsführung greift bei Scheitern persönlich ein [42].
- **Kundenstrategie.** Konsolidierung auf einen Strategiepartner; optionale IT-Ausgaben eingefroren, bis der SAP-Übergang stabil ist; S/4-Template-Bewertung und SEQ-Master-Nachfolger ab 2028 [43]. Green Steel: ca. EUR 25 Mio. IT-Budget, 3C wird vor stabilem SAP-Übergang nicht eingeladen; Entscheidung 2027 [44]. Potenzial für später, nicht für dieses Angebot.
- **Schlüsselpersonen-Risiko.** Wissen zu Schnittstellen, Basis und SEQ-Master liegt bei wenigen Personen [45][47][48]. SEQ-Master hat keinen offiziellen Support, Admin-Zugang bei einer Person [47].
- **Schnittstellen.** Ein Änderungsrisiko für die IDoc-/PI-PO-Schnittstelle zum EDI-Partner ist dokumentiert; Maßnahmen: formaler Change-Prozess, gemeinsame Tests [49][33].
- **TISAX.** Der Netzwerksegmentierungs-Befund muss bis zum Re-Audit geschlossen sein; verschobene Sicherheitsbefunde nach Übergabe sind ein dokumentiertes Risiko [50].
- **Kommerzielle Position 3C.** Blended-Satz im Konto EUR 860/Tag, Zielmarge 20 %, Ist 14,3 % [41]. Festpreise sind auf ca. EUR 720/Tag kalkuliert, um das Preisniveau des Vorgängers zu treffen; Benchmark Vorgänger ca. EUR 780/Tag [41]. Bis zu 6 % weiterer Rabatt onshore, wenn der Run an 3C geht [41].
- **Account-Team.** Client Partner Ingolf Sartorius, Account Executive Valeska Moorhouse, Bid Manager Delphine Achterberg, Solution Architect SAP/Integration Anouk Bellaviste [37]. Die Owner-Fragen zur Ausschreibung gehen an Ingolf Sartorius.

## 3. Kommerzielle Herleitung

- **Methode Lot A (Festpreis pro Meilenstein).** Aufwand × Blended-Satz plus 8–15 % Risikopuffer [1]. Der Blended-Satz muss im Band 650–1.050 EUR/Tag liegen [6]. 720 EUR/Tag liegt im Band, hat aber im laufenden Projekt zu einer negativen Marge geführt [38][41]. Deshalb: keine Übernahme von 720 EUR/Tag für Lot A ohne verifizierte Baseline. Konkrete Summe erst nach Phase 0 (Aufwandsschätzung aus Baseline, nicht aus der bestehenden Dokumentation). Keine Zahl in A.
- **Preisstruktur Phase 0.** Gesondert kalkulierbar, weil es die Baseline erzeugt. Kunde bekommt damit einen festen Preis für die Verifizierung, ohne den Gesamtfestpreis vor dem Gate zu binden. Begründung: R6 verlangt einen einzigen Re-Baseline-Gate [RFP §3].
- **Freigabestufen (nach Commercial Principles).**
  - Angebot über EUR 1 Mio. TCV → Deal Desk-Prüfung [6].
  - Lot A allein (Budget EUR 2,4 Mio. [44]) → Deal Desk Lead bis EUR 5 Mio. [6]. Mit Lot B als mehrjährigem Run ist die Gesamt-TCV nicht dokumentiert; bei > EUR 5 Mio. Commercial Board bis EUR 25 Mio. [6].
  - Non-standard-Terms (Re-Baseline-Gate, at-risk-Anteil an Abnahme statt Stabilisierung) → Legal und Finance [6].
  - Abweichung von Rate Bands → Deal Desk [6].
- **At-risk 20 %.** Im Band 15–30 % des OutcomeShare-Modells [7]. Problem: OutcomeShare greift erst nach sechs Monaten Stabilisierung [8]. Der Kunde verlangt at-risk für den Cut-over 2027 (R3). Deshalb an Meilenstein-Abnahme binden, nicht an Stabilisierungs-Outcome. Das ist eine Abweichung vom Standardmodell → Legal/Finance.
- **Lot B.** Service mit Basisgebühr plus Outcome-Anteil auf Ticket-Volumen und Verfügbarkeit [15][7]. Reifegrad OutcomeShare 5/10 [7] — in A als Modell dargestellt; vor Abgabe intern entscheiden, ob es als Pilot mit Baseline-Phase (6–8 Wochen [8]) formuliert wird. Verhandlungsspielraum: bis 6 % onshore bei Run-Zuschlag [41].
- **Indexierung und Zahlung.** RFP verlangt Indexierung wie im Rahmenvertrag. Der Rahmenvertrag hat eine Indexierung mit Cap 3 % und 4 % Rabatt über EUR 5 Mio./Jahr [41]. Die Commercial Principles setzen 2–5 % Collar und 30 Tage Zahlungsziel [6]. Angebot an den Rahmenvertrag anpassen (Cap 3 %).

## 4. Risiken für 3C (Top 5)

1. **Festpreis auf unverifizierter Basis wiederholt den Fehler des laufenden Projekts.** Gegenmaßnahme: Phase 0 als Gate; Gesamtpreis erst nach Gate binden; Abnahme nur mit automatischen Nachweisen [1][2][12].
2. **R6 verlangt keine Change Requests für Mängel der bestehenden Dokumentation.** Das lässt sich mit dem verifizierten Ist-Zustand nicht halten [39]. Gegenmaßnahme: im Angebot klar als Abweichung benennen (Tabelle in A). Ohne Zustimmung von Legal/Finance nicht abgeben.
3. **Schlüsselpersonen.** Wissen konzentriert bei wenigen Personen (CDS-Status bei einer Person [39], SEQ-Master [47], SAP Basis [48]). Gegenmaßnahme: zwei benannte Personen je kritischem Bereich bis Monat 3; Wissensdatenbank mit Onboarding-Playbook [19]. Zusage in A als „partly“ markiert, bis die Staffing-Bestätigung vorliegt.
4. **TISAX und Sicherheitsbefunde nach Übergabe.** Gegenmaßnahme: Schließung der Befunde als Service-Level in Lot B; Nachweis vor erstem Datenzugriff [50][34]. Kein 3C-TISAX-Nachweis im verbundenen Bestand gefunden (siehe Lücken).
5. **Änderungen an IDoc/PI-PO betreffen OEM-Datenflüsse.** Gegenmaßnahme: Change-Freeze für Schnittstellen während Cut-over; gemeinsamer Test mit EDI-Partner [49][33][20].

## 5. Nicht an den Kunden

- Alle Angaben aus `confidential`-Konzepten: Marge, effektiver Satz und Projektstatus [38]; Schätzungen zum CDS-Bestand [39]; Vorgeschichte und Kritik am Vorgänger [40]; kommerzielle Konditionen, Rate Card, Benchmark [41]; Budgets und Entscheidungsdruck [44]; Kundenstrategie 2028 [43]; Risiken zu Personen, SEQ-Master, Schnittstellen und TISAX [42][45][46][47][48][49][50].
- Personenbezogene Einschätzungen aus Interviews (Namen von Mitarbeitenden des Kunden mit Bewertungen).
- Rate Bands und Freigabestufen [6], interne Margen, Blended-Sätze.
- Account-Team-Details [37] und Hinweis auf Green Steel als späteren Einstieg [44].
- HANA-Testinstanz mit 512 GB [36]: intern, weil die Dimensionierung als Risiko gilt.

## 6. Lücken

- **Keine Zeitangabe zur Produktion am 30.6.2027 (R11)**: keine Referenz, kein Plan im Bestand. Plan muss erstellt werden.
- **Fallback 2 h (R3)** und **Downtime 4 h**: Referenz zeigt max. unter 30 h pro Welle [14]. Keine Belege für 4 h.
- **CDS-spezifische Methode (R1)**: Bestand zeigt Custom-Code-Analyse [12][9], nicht CDS-Views. Methode muss in Phase 0 validiert werden.
- **Regressionsabdeckung 90 % (R2)**: keine Kennzahl im Bestand.
- **Produktivitätsgewinn durch KI (R9)**: keine messbare Angabe in den verbundenen Bundles. Nicht zusagen.
- **Restore 2 h (R10)** im Standard: AppRun 4 h [16], AutonomousOps 1 h nur für freigegebene Runbook-Klassen im Pilot (Reifegrad 3/10) [18]. Kein dokumentierter 2-h-Standard.
- **3C-TISAX-Nachweis (R8)**: kein Konzept gefunden. Frage an Owner der Ops-Organisation (Vikram Choudhary für AppRun, Ayesha Siddiqui für AutonomousOps) — der Owner muss den Nachweis selbst bestätigen.
- **Widerspruch zu klären**: Die Initiativen-Bewertung nennt das HANA-Projekt als „Fixed-price award to 3C“ [44]. Die RFP beschreibt eine Ausschreibung für Lot A mit einem weiteren Bieter (RFP §1, Einleitung). Die RFP nennt zudem „the running migration contract“ (Q1 2027). Ob es sich um einen Re-Bid oder eine Neuvergabe handelt, ist nicht dokumentiert. Frage an Ingolf Sartorius (Client Partner) klären, bevor das Angebot final ist.
- **Stale-Hinweise**: keine. Konzepte haben `stale_after` bis 2027. Einzelne Reifegrade niedrig: AutonomousOps 3/10, OutcomeShare 5/10, onprem 5/10 — nicht als Kernzusage verwenden, außer mit Hinweis.
- **Nicht verbunden**: `portfolio/robotics`, `portfolio/web`, `account/alutech`. Für RFP nicht relevant; kein Bundle im Katalog für 3C-TISAX-Nachweis.

## Owner (nur aus Bundles)

Fixed Scope: Oliver Brennan · AppRun: Vikram Choudhary · RISEPath: Emeka Oyelaran · CleanCore: Franziska Lechner · OutcomeShare: Felix Ostermann · AutonomousOps: Ayesha Siddiqui · KnowledgeCore: Sofía Castellanos · TrustLayer: Margaux Delacroix · onprem: Annika Brandvold · Account: Ingolf Sartorius (Client Partner).
