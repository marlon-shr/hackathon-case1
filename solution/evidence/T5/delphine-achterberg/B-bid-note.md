# NUR INTERN – nicht an den Kunden
# B · Interne Bid Note: SAP Core Completion (Ferrostahl Group, RfP FS-IT-2026-117)

**Datum:** 2026-12-05  
**Verfasser:** 3C Account Team Ferrostahl / Bid Management  
**Vertraulichkeitsstufe:** 3C Vertraulich / Nur für den internen Gebrauch  

---

## 1. Empfehlung in drei Sätzen

1. Wir empfehlen ein entschiedenes Bieten auf die Lose A, B und C, da Ferrostahl ein strategischer Bestandskunde ist, bei dem 3C bereits die Service-Transition leitet und der aggressiv auftretende Zweitbieter Orvanta Transformation Partners verdrängt werden muss<sup class="src">[4]</sup><sup class="src">[17]</sup><sup class="src">[18]</sup>.
2. Unsere Strategie setzt auf ein verbindliches Festpreismodell für Lot A mit 25 % Erfolgshonorar im Risiko (Skin in the Game), um Einkaufsleiter Klaus Hartmanns striktes Wirtschaftlichkeits- und Risikobedürfnis voll zu befriedigen<sup class="src">[11]</sup><sup class="src">[13]</sup><sup class="src">[19]</sup>.
3. Operativ sichern wir die Lieferung ab, indem wir das bestehende Insider-Wissen von Karl-Heinz Böhm nutzen, die Schlüsselentwicklerin Cemile Arslan von ITSC Süd gezielt für 3C gewinnen, den Freelancer Wolfgang Krause vertraglich einbinden und SAP-Basis-Veteran Dieter Grossmann fachlich abholen<sup class="src">[5]</sup><sup class="src">[20]</sup><sup class="src">[21]</sup><sup class="src">[24]</sup><sup class="src">[37]</sup>.

---

## 2. Was wir über den Kunden wissen (über die Ausschreibung hinaus)

### Reale Ursache des ersten Fehlschlags & Zustand der 40 CDS-Views
* Ein externer Berater von ITSC Süd hinterließ 40 ungetestete und undokumentierte CDS-Views; Dieter Grossmann wies Cemile Arslan seinerzeit an, die Arbeit daran einzustellen<sup class="src">[20]</sup><sup class="src">[21]</sup>.
* Von den 40 CDS-Views funktionieren ca. 20 und ca. 20 sind fehlerhaft, im Wesentlichen weil Tabellennamen auf SAP HANA von den Oracle-Altstrukturen abweichen; Cemile Arslan kennt den Status jedes einzelnen Views genau<sup class="src">[20]</sup><sup class="src">[21]</sup>.

### Personelle Lage, Befindlichkeiten und Schlüsselpersonen
* **Cemile Arslan (ITSC Süd):** Letzte verbliebene Entwicklerin eines ehemals fünfköpfigen HANA-Teams; drei Kollegen haben bereits frustriert gekündigt. Arslan wird im First-Level-Ticket-Support verschlissen, verfügt über exzellentes HANA-/CDS-Wissen und wartet aktiv auf ein Übernahmeangebot von 3C<sup class="src">[20]</sup><sup class="src">[37]</sup>.
* **Dieter Grossmann (SAP Basis, ITSC Süd):** 22 Jahre Betriebserfahrung, geht in 2 Jahren in den Ruhestand. Er hält faktisch SAP_ALL-Rechte auf Produktion, umgeht formale Freigabeprozesse durch Direktkorrekturen und blockiert die Zusammenarbeit mit Transition Managerin Sevda Aksoy, da er sie als technisch inkompetent ansieht. Er öffnet sich nur bei tiefer fachlicher Kompetenz (z. B. rdisp-Parameter, Undo-Tablespace)<sup class="src">[21]</sup><sup class="src">[38]</sup>.
* **Wolfgang Krause (Freelancer SEQ-Master):** Entwickelte den Bandsequenzer in Delphi mit Btrieve-DB auf einem unvirtualisierten Windows Server 2008 R2 (Hardware marode, USB-Seriell-Adapter mit Klebeband fixiert). Krause hält Informationen bewusst vage, um seine Unverzichtbarkeit für einen Folgevertrag zu sichern<sup class="src">[23]</sup><sup class="src">[24]</sup><sup class="src">[38]</sup>.
* **Karl-Heinz Böhm (jetzt 3C Transition Engineer):** War früher bei ITSC Süd und fungierte jahrelang als inoffizieller Stellvertreter von Wolfgang Krause für SEQ-Master. Er kennt sämtliche Schwachstellen der Flat-File-Schnittstelle und des Delphi-Codes<sup class="src">[5]</sup><sup class="src">[24]</sup>.
* **Lena Hofmann (Ferrostahl IT):** Wirtschaftsinformatikerin mit hoher Affinität zu Cloud und CI/CD, wird aktuell mit Ticketsortierung unterfordert. IT-Leiter Thomas Wagner empfiehlt sie ausdrücklich als interne Verbündete für 3C<sup class="src">[39]</sup>.
* **Key User Aylin Demir (Logistik) & Melek Yılmaz (Finanzen):** Demir hält den Betrieb bei Sequenzfehlern über informelle Absprachen mit der Schichtleitung aufrecht<sup class="src">[34]</sup>. Yılmaz fordert strikte Revisionssicherheit (GoBD) für Kreditorenbuchhaltung, MIRO-Prüfung und den Zahllauf am 25. des Monats, da fehlerhafte SEQ-Master-Rückmeldungen Buchungsdifferenzen erzeugen<sup class="src">[35]</sup>.

### Technische Infrastruktur & Sicherheitsbefunde
* Die Oracle-Produktionsdatenbank ist 3,8 TB groß mit Replikation nach Chemnitz; der Undo-Tablespace wurde manuell auf 120 GB vergrößert, um ORA-01555-Fehler bei nächtlichen Batches abzufangen<sup class="src">[22]</sup>.
* Information Security Officer Ralf Zimmermann mahnt den TISAX-Auditbefund 14b (fehlende Netztrennung Office/Produktion) an, der vor dem Re-Audit in 18 Monaten gelöst werden muss, da sonst der Verlust der TISAX-Stufe „Sehr hoch“ und OEM-Kündigungen drohen<sup class="src">[31]</sup>.
* Datenschutzbeauftragter Jürgen Beck verlangt strikt den Abschluss einer AVV nach Art. 28 DSGVO, TOM-Prüfung und Löschkonzepte für personenbezogene Daten in SAP-Z-Tabellen vor dem ersten Datenzugriff<sup class="src">[32]</sup>.

---

## 3. Kommerzielle Herleitung

### Vertragsmodell & Tagessätze
* **Lot A (HANA Completion):** Festpreisvertrag mit Meilensteinabnahmen nach `3C.FixedScope`<sup class="src">[11]</sup>.
  * Kalkulationsgrundlage Festpreis: Blended Day Rate von ca. 720 EUR/Tag (angepasst an das Preisniveau des Altdienstleisters von ca. 780 EUR/Tag und zur Abwehr von Orvanta)<sup class="src">[15]</sup><sup class="src">[17]</sup>.
  * Account-Rahmenkonditionen: Dreijahresvertrag (2026), Rate Card (Offshore 380 EUR, Nearshore 620 EUR, Onshore Consultant 1.050 EUR, Senior 1.380 EUR, Architect 1.620 EUR; Blended 860 EUR)<sup class="src">[15]</sup>.
* **Erfolgsmodell (Skin in the Game, R7):** 25 % des Festhonorars von Lot A stehen im Risiko gemäß `3C.OutcomeShare`<sup class="src">[13]</sup>. Dies übertrifft die Kundenforderung von mindestens 20 % und bewegt sich exakt innerhalb der dokumentierten 3C-Spanne von 15–30 % Honoraranteil im Risiko<sup class="src">[13]</sup>.
* **Lot B (Run on HANA):** Mehrjähriger Servicevertrag unter `3C.AppRun` und `3C.ManagedCloud` mit festem Ticketvolumenkorridor und jährlichen Produktivitätssteigerungen<sup class="src">[25]</sup><sup class="src">[26]</sup><sup class="src">[27]</sup>.
* **Lot C (Path beyond HANA):** Festpreis-Beratungspaket für die S/4HANA-Entscheidungsgrundlage 2028+ nach `3C.FixedScope`<sup class="src">[6]</sup><sup class="src">[7]</sup><sup class="src">[11]</sup>.

### Deal Governance & Freigabestufen
Gemäß den verbindlichen kommerziellen Grundsätzen (`portfolio/commercial-models:overview/commercial-principles`)<sup class="src">[14]</sup> gelten folgende Freigabestufen:
* **Gesamtvolumen:** Lot A (ca. 1,8 Mio. EUR) + Lot B (3 Jahre AMS ca. 3,6 Mio. EUR) + Lot C (ca. 0,2 Mio. EUR) = ca. 5,6 Mio. EUR Gesamtvertragswert (TCV).
* **Zuständiges Gremium:** Da das Gesamtvolumen 5 Mio. EUR übersteigt, ist die Freigabe des **Commercial Board** (zuständig bis 25 Mio. EUR) zwingend erforderlich<sup class="src">[14]</sup>.
* **Zusatzfreigaben:** Die Abweichung des Festpreis-Kalkulationssatzes (720 EUR vs. 860 EUR Account-Mischsatz) sowie die Vereinbarung einer 25%igen Malus-Regelung erfordern das formale Sign-off von Legal & Finance sowie die Registrierung im Deal Desk Register<sup class="src">[14]</sup>.
* **Margensteuerung:** Die laufende HANA-Migration wies bisher eine negative Marge auf; der Ist-Deckungsbeitrag auf dem Account liegt bei 14,3 % (Ziel: 20 %)<sup class="src">[16]</sup>. Die Unterdeckung darf laut interner Vorgabe nicht vor dem ersten Meilenstein-Review an den Kunden überwälzt werden; die Kompensation erfolgt über die rentable Betriebsphase (Lot B)<sup class="src">[15]</sup><sup class="src">[16]</sup>.

### Herleitung der Zusagen aus A
1. **Zusage 1: Baseline-Klassifizierung in 10 Arbeitstagen (RfP: 15 Tage):**
   * *Beleg:* 3C.CleanCore Code Factory und automatisierte ATC-Scans klassifizieren Codebestände industriell in wenigen Tagen<sup class="src">[7]</sup><sup class="src">[8]</sup>.
   * *Puffer:* 5 Arbeitstage Sicherheitspuffer gegenüber der RfP-Frist von 15 Tagen.
   * *Folge bei Verfehlen:* 5 % Malus auf Meilenstein 1 (genehmigt durch Deal Desk im Rahmen des Outcome-Share-Modells)<sup class="src">[13]</sup><sup class="src">[14]</sup>.
2. **Zusage 2: Cut-over-Downtime &le; 3,5 h & Fallback &le; 90 min (RfP: &le; 4 h / &le; 2 h):**
   * *Beleg:* 3C.RISEPath Factory-Runbooks und 4 Dress Rehearsals mit realen Datenmengen; Referenzen belegen wochenendtaugliche Cutovers bei großen Industrie- und Pharmakunden<sup class="src">[6]</sup><sup class="src">[9]</sup><sup class="src">[10]</sup>.
   * *Puffer:* 30 Minuten Puffer auf die maximale Ausfallzeit und 30 Minuten Puffer auf den Fallback.
   * *Folge bei Verfehlen:* 10 % Malus auf den Cut-over-Meilenstein (genehmigt durch Commercial Board)<sup class="src">[13]</sup><sup class="src">[14]</sup>.
3. **Zusage 3: 0 verlorene/duplizierte IDocs & 0 Linienstopps (RfP: 0):**
   * *Beleg:* Technische Absicherung der SAP-zu-SEQ-Master-Dateischnittstelle und ALE-Serialisierung durch Karl-Heinz Böhm und das 3C Transition Team<sup class="src">[4]</sup><sup class="src">[5]</sup><sup class="src">[36]</sup>.
   * *Puffer:* Umfassende Vorab-Lasttests im Rahmen von Rehearsal 3 und 4.
   * *Folge bei Verfehlen:* 10 % Malus auf den Rehearsal-/Cut-over-Meilenstein plus Nachbesserung auf 3C-Kosten (genehmigt durch Commercial Board)<sup class="src">[13]</sup><sup class="src">[14]</sup>.
   * *Gesamtrisiko:* 5 % + 10 % + 10 % = 25 % des Lot-A-Honorars im Risiko<sup class="src">[13]</sup>.

---

## 4. Risiken für 3C (Top 5) mit Gegenmaßnahmen

1. **Risiko: Margenunterdeckung durch verdeckte Altlasten in den 40 CDS-Views und ABAP-Z-Objekten**<sup class="src">[16]</sup><sup class="src">[20]</sup>.
   * *Gegenmaßnahme:* Nutzung des vertraglichen Re-Baselining-Gates bei Meilenstein 1 (Tag 10) mit verbindlicher Deckelung auf max. +10 % Aufwand<sup class="src">[11]</sup>; Abwerbung/Einstellung von Cemile Arslan zur sofortigen Lokalisierung der defekten Views<sup class="src">[20]</sup><sup class="src">[37]</sup>.
2. **Risiko: Wissensblockade und Sabotage durch Dieter Grossmann gefährdet Cut-over und Batch-Stabilität**<sup class="src">[21]</sup><sup class="src">[22]</sup>.
   * *Gegenmaßnahme:* Direkte fachliche Einbindung auf Augenhöhe über SAP-Basis-Architektin Anouk Bellaviste (Ansprache über rdisp-Parameter und Undo-Sizing)<sup class="src">[5]</sup><sup class="src">[21]</sup>; schrittweise Überführung seines Wissens in den RAG-Assistenten 3C.KnowledgeCore<sup class="src">[30]</sup>.
3. **Risiko: Ausfall des SEQ-Master-Servers während der Migration führt zu Produktionsstopp und Malus**<sup class="src">[13]</sup><sup class="src">[23]</sup>.
   * *Gegenmaßnahme:* Beauftragung von Wolfgang Krause über einen befristeten Beratervertrag via Transition Management<sup class="src">[38]</sup>; Begleitung aller Schnittstellentests durch Karl-Heinz Böhm<sup class="src">[5]</sup><sup class="src">[24]</sup>; Beschleunigung der Server-Virtualisierung vor dem Haupt-Cut-over<sup class="src">[36]</sup>.
4. **Risiko: Aggressiver Preiskampf durch Orvanta Transformation Partners (Zweitbieter)**<sup class="src">[17]</sup>.
   * *Gegenmaßnahme:* Positionierung als nahtloser Integrator ohne Reibungsverluste zum laufenden Providerwechsel<sup class="src">[4]</sup>; mutige Zusage von 25 % Skin in the Game zur Aushebelung von Orvantas reinem Preisfokus<sup class="src">[13]</sup>.
5. **Risiko: Vertragliche Haftung für 2-Stunden-Restore-Zeiten bei komplexen Applikationsfehlern in Lot B**<sup class="src">[25]</sup>.
   * *Gegenmaßnahme:* Offene Ausweisung als Abweichung in Präsentation A; Festhalten an der Standard-SLA von 4 Stunden für Applikationsfehler<sup class="src">[25]</sup> und 1 Stunde für AIOps-automatisierte Runbooks<sup class="src">[28]</sup>; Angebot eines 2-Stunden-SWAT-Teams nur gegen 15%igen Aufpreis.

---

## 5. Nicht an den Kunden (Zurückgehaltene Fakten und Quellen)

* **Abwerbungswunsch von Cemile Arslan (`account/ferrostahl:interviews/2026-07-15-cemile-arslan` [20], [37]):**
  * *Grund:* Hochgradig vertrauliche Personalie; offene Thematisierung würde Vorwürfe unlauteren Wettbewerbs gegenüber ITSC Süd auslösen und das Verhältnis zu Bernd Fischer belasten.
* **Prozessverstöße und SAP_ALL-Rechte von Dieter Grossmann (`account/ferrostahl:interviews/2026-07-15-dieter-grossmann` [21]):**
  * *Grund:* Bloßstellung eines langjährigen Mitarbeiters; Gefährdung der ohnehin fragilen Kooperationsbereitschaft.
* **Maroder Zustand der SEQ-Master-Hardware (geklebter Adapter, Windows 2008 R2) (`account/ferrostahl:interviews/2026-07-16-wolfgang-krause` [23]):**
  * *Grund:* Peinlich für Ferrostahl-IT und Rechenwerk Stuttgart; wird rein operativ über das laufende Projekt `account/ferrostahl:projects/seq-master-stabilisation` gelöst.
* **Karl-Heinz Böhms frühere inoffizielle Rolle als SEQ-Master-Backup (`account/ferrostahl:interviews/2026-07-15-karl-heinz-boehm` [24]):**
  * *Grund:* Könnte vertragsrechtliche Streitigkeiten mit dem Altdienstleister über unerlaubte Nebentätigkeiten provozieren.
* **Interne Margen (negative HANA-Marge, 14,3 % Ist-Marge) und Kalkulationssätze (`account/ferrostahl:commercial/commercial-terms` [15], [16]):**
  * *Grund:* Geschäftsgeheimnis von 3C; Kenntnis der 720-EUR-Basis würde Ferrostahls Verhandlungsposition im Einkauf schwächen.
* **Interne Freigabegremien (Deal Desk, Commercial Board) (`portfolio/commercial-models:overview/commercial-principles` [14]):**
  * *Grund:* Reine Innenverhältnis-Governance.
* **Wettbewerber-Profil von Orvanta Transformation Partners (`account/ferrostahl:commercial/competitors` [17]):**
  * *Grund:* Interne Presales-Analyse; darf nicht im Kundenangebot auftauchen.
* **Eskalationsbereitschaft von Geschäftsführer Frank Weber (`account/ferrostahl:commercial/risks` [19]):**
  * *Grund:* Interne Einschätzung der Führungskultur.

---

## 6. Lücken & Ansprechpartner

### Dokumentationslücken in den Bundles
1. **Oracle-Lizenz- und Wartungsstatus:** In den Bundles ist nicht dokumentiert, bis zu welchem Datum die Oracle-Datenbanklizenzen und Supportverträge bei Ferrostahl aktiv bleiben, falls ein Rollback nach Juni 2027 erforderlich würde.
2. **Budgetfreigabe für Wolfgang Krause:** Die formale Freigabe des Budgets für Krauses sechsmonatigen Beratervertrag durch Klaus Hartmann ist in den Dokumenten noch als offen („pending approval“) vermerkt<sup class="src">[38]</sup>.
3. **Berechtigungskonzept für Grossmann-Nachfolge:** Es existiert noch kein dokumentiertes Ziel-Berechtigungskonzept zur schrittweisen Entziehung der SAP_ALL-Rechte vor dem Cut-over.

### Relevante Offering Owner aus den Knowledge Bundles
* **Emeka Oyelaran** (Offering Owner `3C.RISEPath`, `portfolio/sap:items/rise-path`): Für Detailabstimmungen zu Cut-over-Rehearsals und S/4HANA-Migrationskorridoren in Lot C.
* **Franziska Lechner** (Offering Owner `3C.CleanCore`, `portfolio/sap:items/clean-core`): Für die Einbindung der Code Factory und automatisierte CDS-View-Reparaturmuster.
* **Oliver Brennan** (Offering Owner `3C.FixedScope`, `portfolio/commercial-models:items/fixed-scope`): Für die vertragliche Ausgestaltung des Day-10-Re-Baselining-Gates und der Meilensteinabnahmen.
* **Felix Ostermann** (Offering Owner `3C.OutcomeShare`, `portfolio/commercial-models:items/outcome-share`): Für die juristische und rechnerische Formulierung der Malus- und KPI-Messregeln (25 % Fee at Risk).
* **Vikram Choudhary** (Offering Owner `3C.AppRun`, `portfolio/operations:items/app-run`): Für die Definition der Lot-B-Betriebsübergabe und Ticketkorridore.
* **Margaux Delacroix** (Offering Owner `3C.TrustLayer`, `portfolio/ai:items/trust-layer`): Für die KI-Governance-Zertifizierung und datenschutzkonforme Testautomatisierung.
* **Sofía Castellanos** (Offering Owner `3C.KnowledgeCore`, `portfolio/ai:items/knowledge-core`): Für die Konfiguration des RAG-basierten Wissensassistenten zur Übergabe an Ferrostahl.
