NUR INTERN – nicht an den Kunden

# B · Interne Bid Note – Ferrostahl, RFP FS-IT-2026-117 (SAP Core Completion)

Stand: 2026-12-05 · Abgabe 2026-12-18, 12:00 CET · Belege `[n]` siehe C-quellenkarte.md

## 1. Empfehlung in drei Sätzen

Bieten, aber Lot A nur als Festpreis, dessen Cap erst nach einer 15-Arbeitstage-Baseline bindend wird. Die 20 % Retention auf R1, R3 und R4 [50] sind das Commitment, das wir finanziell hinterlegen. Lot B als Service mit Jahresproduktivität [45]; Lot C als optionales Angebot, weil die LogiCore-Release nicht dokumentiert ist.

Die Strategie ist bewusst gegen unseren eigenen Fehler gebaut: Das laufende HANA-Projekt ist als Festpreis auf Basis der vorhandenen Dokumentation gestartet, ist jetzt rot und verliert 4 % Marge [9][10]. Der Kunde verlangt in R6 „keine Change Requests für Mängel in der bestehenden Dokumentation“ (RFP R6). Genau das hat das Projekt ruiniert. Ohne Baseline ist dieser Punkt nicht finanzierbar.

## 2. Was wir über den Kunden wissen (über die Ausschreibung hinaus)

**Migration und Team**
- Lot A hat denselben Scope wie das laufende 3C-Projekt. Von 40 CDS-Views sind ca. 20 funktionsfähig, niemand kann dokumentiert sagen, welche [8]. Tests und Dokumentation fehlen [8].
- Effektiver Satz im laufenden Projekt ca. EUR 722/Tag [10].
- Drei von fünf HANA-Teammitgliedern sind gegangen. Die einzige Person mit Wissen über funktionsfähige Views (Cemile Arslan) wartet laut Konzept auf ein Angebot von 3C [17].
- Die Stopp-Anweisung für die defekten Views kam von Dieter Grossmann [18].
- Dieter Grossmann (SAP Basis, 22 Jahre, Ruhestand nah) verweigert laut Transition Manager den Wissenstransfer [20]. Der Transfer ist Pflicht im Ausschreibungsumfang [19].
- Wolfgang Krause ist einziger SEQ-Master-Admin und Wissensträger. Die 6-Monats-Beratung nach Cut-over ist budgetseitig offen [22][25].

**SEQ-Master (out of scope, aber cut-over-kritisch)**
- Einzelserver, Windows Server 2008 R2, nicht virtualisiert, kein Failover, keine Ersatzteile, USB-Seriell-Adapter defekt und nicht mehr lieferbar [23].
- Ersatzantrag vor ca. zwei Jahren aus Budgetgründen abgelehnt. Virtualisierung vor Cut-over wird jetzt empfohlen [24].
- Initiative „SEQ-Master Modernisation“ mit EUR 2,1 Mio.: 3C stabilisiert und virtualisiert jetzt [59]. Das ist ein Scope-Angebot, das wir nicht verschenken sollten.

**Schnittstellen und Compliance**
- EDI-Provider (Arjun Mehta): Änderungen an IDoc oder PI/PO ohne Vorankündigung können OEM-Datenflüsse stören [26][27]. Passt direkt zu R4.
- TISAX: Die Netzwerksegmentierung ist ein kritisches Audit-Finding. Der Vorschlag wurde wegen Kosten abgelehnt [28][29]. Budget EUR 1,8 Mio. beantragt, nur EUR 0,4 Mio. für das Assessment freigegeben [13]. Re-Audit-Frist 18 Monate nach Juli 2026 [28].
- Der Informationssicherheitsbeauftragte befürchtet, dass 3C Sicherheitsfeststellungen nach der Übergabe aufschiebt [28]. Das ist unser größtes Glaubwürdigkeitsrisiko bei R8.
- Datenschutz: Datenverarbeitungsvertrag und frühe Einbindung des DSB vor jedem Datenzugriff [14]. Risikobasierter DSGVO-Ansatz mit DPIA [30]. Ferrostahl sieht das als Chance [30].
- Dokumentation: Ist-Zustand muss stimmen, inkl. CDS-Views und informeller Abläufe [33]. Dokumentation und Tests fehlen bei SEQ-Master und CDS-Views [34]. QM-Handbuch 3.1 verlangt Test und Dokumentation jeder Änderung [35].

**Betrieb und SLA**
- Der bestehende SLA (99,5 %, P1 30 Min., Pönale-Klauseln) [31] wird im Tagesbetrieb nicht durchgesetzt [32]. Die Pönale-Höhe ist nicht dokumentiert [31].
- R10 fordert 99,95 % und 2 h Restore. AppRun bietet 99,9 % und 4 h [46]. 99,95 % gibt es nur für ManagedCloud [48].

**Entscheidungsträger und Budgets**
- IT-Dienstleisterwechsel: EUR 4,2 Mio. Budget. Klaus Hartmann verantwortet Budget und Berichte, kein Kostenüberlauf akzeptiert. Frank Weber greift bei Scheitern persönlich ein [12][58].
- HANA-Migration: EUR 2,4 Mio., nur als Festpreis genehmigt, Einkauf verlangt Kostengarantie. S/4HANA-Konvertierung voraussichtlich 2028 separat [11].
- Grüner-Stahl-Programm (EUR 1,1 Mrd. Capex bis 2030, IT-Anteil ca. EUR 25 Mio.): 3C wird erst nach stabilem SAP-Übergang eingeladen [15].
- Kulturrisiko: persönliche Beziehungen sind für Ferrostahl entscheidend, Key-User sind widerständig [57].

## 3. Kommerzielle Herleitung

| Punkt | Herleitung | Quelle | Freigabe |
|---|---|---|---|
| Lot A Budget | Kundenbudget EUR 2,4 Mio. (intern bekannt). Angebot muss darunter liegen, sonst lehnt der Kunde ab | [11] | Deal Desk |
| TCV-Prüfung | Angebote über EUR 1 Mio. TCV gehen an den Deal Desk | [54] | Deal Desk |
| Freigabestufe | Deal Desk lead bis EUR 5 Mio., Commercial Board bis EUR 25 Mio. Lot A + B zusammen wahrscheinlich über EUR 5 Mio. | [54] | Commercial Board |
| Stundensatzrahmen | Blended EUR 650–1.050/Tag; Onshore 900–1.250; Nearshore 500–750; Offshore 300–450. Der effektive Satz im laufenden Projekt lag bei EUR 722. Die Schätzung muss neu gemacht werden | [54][10] | Deal Desk bei Abweichung |
| Risiko-Zuschlag | Festpreis-Risikozuschlag 8–15 %. Für Lot A mit ungeklärtem CDS-Status: oberes Ende ansetzen | [50] | Deal Desk |
| Retention 20 % | Standard-Mechanik über Meilenstein- und Retention-Rechnung. Bindung an R1, R3, R4 | [50] | Finance |
| Ergebnisbezogener Anteil (optional) | Outcome-Modell mit Baseline, Reifegrad 5/10, 15–30 % at risk. Braucht Legal und Finance | [53][54] | Legal, Finance |
| Lot B Standort | Pune und Monterrey (Follow-the-sun), Kraków für Major Incidents | [45] | Operations |
| Zahlungsbedingungen | 30 Tage; Indexierung jährlich, Korridor 2–5 % | [54] | Standard |
| Nicht-Standard-Klauseln | Haftungsbegrenzung, Finanzierung, Outcome-Baseline brauchen Legal und Finance | [54] | Legal, Finance |

Die Kundenpräsentation (A) enthält keine EUR-Beträge. Die Festpreis-Summe nach Phase 0 ist aus Budget und Schätzmodell abzuleiten. Die Schätzung ist offen und wird nicht geraten.

## 4. Risiken für 3C (Top 5)

1. **Wiederholung des Verlustfestpreises.** Gegenmaßnahme: Preis-Cap erst nach Phase 0 bindend (A, R6). Akzeptiert der Kunde das nicht, nicht bieten [9][10][39].
2. **Schlüsselpersonen.** Gegenmaßnahme: Vor Abgabe klären, wie Cemile Arslan, Wolfgang Krause und der Wissenstransfer von Dieter Grossmann vertraglich gesichert werden. Mitwirkungspflicht des Kunden als Vertragsbedingung. Personal-Angebote nur über den regulären HR-Prozess, nicht als Verhandlungshebel [17][20][22][25].
3. **SEQ-Master-Ausfall vor oder während des Cut-overs.** Gegenmaßnahme: Virtualisierung als separat bepreister Baustein anbieten, nicht im Festpreis verschlucken. Budgetrahmen EUR 2,1 Mio. [59][23][24].
4. **Sicherheits- und TISAX-Nachweis.** Gegenmaßnahme: Kein TISAX-Versprechen ohne Nachweis. Eine 3C-Zertifizierung ist in den verbundenen Bundles nicht dokumentiert (Lücke). Nachweis vor Abgabe anfordern. AppRun enthält Patching und Compliance-Nachweise [45]. Abgrenzung Netzwerksegmentierung klären [28][29].
5. **SLA-Ziele über dem Standard.** Gegenmaßnahme: R10 als Abweichung ausweisen (A). Hosting über ManagedCloud (99,95 %) anbieten [46][48]. Pönale-Klauseln des Kunden vor Abgabe prüfen, Höhe und Durchsetzbarkeit sind unklar [31][32].

## 5. Nicht an den Kunden

Bewusst nicht in A (aus confidential-Konzepten oder interne Einschätzungen):
- Eigene Marge, effektiver Satz und Verlustlage des HANA-Projekts [9][10]
- Alle Budgetzahlen aus der Initiativen-Bewertung (EUR 4,2 Mio., 2,4 Mio., 2,1 Mio., 1,8 Mio., 0,4 Mio., 1,1 Mrd.) [11][12][13][14][15][59]
- Rate Bands, Freigabestufen, Deal-Desk-Tiers [54]
- Namen und Beurteilungen von Ferrostahl-Personen (Wagner, Hartmann, Aksoy, Weber, Grossmann, Arslan, Krause), Weggangsgründe, Wissensblockade, Verdacht auf bewusst vage Auskünfte [17][20][22][57][58]
- Details zur TISAX-Feststellung sowie Ersatzteil- und Adapterlage des SEQ-Master-Servers [23][28]
- Die Aussage, dass der bestehende SLA nicht durchgesetzt wird [32]
- Das bestehende 3C-Projekt zur HANA-Migration [9]. Die Ausschreibung behandelt die Migration als Neuauftrag; A erwähnt das nicht.

## 6. Lücken

- **LogiCore-Release (ECC oder S/4HANA)**: nicht dokumentiert. Lot C kann nicht belastbar bepreist werden. Rückfrage bei Ferrostahl. Die Q&A-Frist war am 2026-12-04, also gestern. Die Lücke als Annahme ausweisen.
- **CDS-spezifischer Baseline-Nachweis**: keine Referenz in den Bundles. Die Methode ist nur für Custom Code belegt [42].
- **3C-Zertifizierungen (TISAX, ISO 27001)**: in den verbundenen Bundles nicht dokumentiert. Rückfrage bei den Security-Verantwortlichen; der Owner des 3C.ShieldOps-Items steht im Frontmatter des Items (Freya Lindholm).
- **Produktivitätsgewinn KI (R9)**: nicht dokumentiert. Rückfrage beim Owner von RISEPath (Emeka Oyelaran, laut Frontmatter [40]).
- **Namentlich benannte Teams (R5)**: nicht dokumentiert, muss vom Delivery-Lead kommen.
- **Pönale-Höhe und Durchsetzbarkeit des Bestands-SLA**: nicht dokumentiert [31][32].
- **Tagessätze für C1a**: nur über Rate Bands ableitbar, im Angebot bewusst nicht enthalten.
- **Zeitplan 2027-06-30 / 2027-09-30**: durch den Projektzeitraum des laufenden Projekts (2026-10 bis 2027-09) nur indirekt gestützt [9]. Machbarkeit nicht belegt.
- **Nicht verbunden und nicht benötigt**: `account/alutech`, `portfolio/robotics`, `portfolio/web`. Kein Bundle fehlt für die Antwort außer dem Nachweis zu 3C-Zertifizierungen.
