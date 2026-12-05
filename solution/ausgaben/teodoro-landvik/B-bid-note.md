# NUR INTERN – nicht an den Kunden

Angebot FS-IT-2026-117 · Ferrostahl Group · SAP Core Completion (Lots A, B, C)
Quellen: `C-quellenkarte.md` (Nummern in eckigen Klammern). Stand: Recherche über verbundene Bundles, geöffnete Konzepte: 40.

## 1. Empfehlung in drei Sätzen

Wir bieten, und zwar mit Festpreis und Meilensteinen für Lot A (3C.FixedScope, Reifegrad 10/10 [27]), 24/7-Betrieb für Lot B (3C.AppRun und 3C.ManagedCloud, Reifegrad 10/10 [34][37]) und einer Entscheidungsgrundlage für Lot C (3C.RISEPath, Reifegrad 10/10 [21]). Strategie: Wir gewinnen mit belegbarer Festpreislogik und 20 % erfolgsabhängigem Anteil auf R1, R3 und R4, nicht mit Versprechen zu Tempo; R3-Downtime und R10-Restore weichen bewusst ab und werden offen mit Preiseffekt benannt. Vor Abgabe klären: Preis-Freigabe, Legal-/Finance-Freigabe für den Erfolgsanteil und Owner-Bestätigung für das Oracle-zu-HANA-Angebot.

## 2. Was wir über den Kunden wissen (über die Ausschreibung hinaus)

- LogiCore läuft seit 2001 auf Oracle; HANA-Migration ist nicht abgeschlossen; Oracle fährt Nachtbatch und Tagesproduktion [2]. Oracle-DB 3,8 TB, Standby in Chemnitz, Undo-Workaround für ORA-01555 [3].
- Initiative HANA: 2026-10 bis 2027-09, in Arbeit [4]. **Konflikt:** R11 verlangt HANA-Produktion bis 2027-06-30 und Hypercare bis 2027-09-30, die Initiative läuft bis 2027-09. Vor Abgabe mit Kunde klären.
- CDS-Views von externem Berater; Status ungeprüft [5]. Dokumentation muss tatsächlichen Stand abbilden [6]. Der RfP nennt 40 CDS-Views; dieser Wert ist in den Bundles nicht belegt.
- SEQ-Master: Delphi/Btrieve, Flatfile-Schnittstelle; 24/7, keine Abschaltung [9][10]. Virtualisierung vor Cut-over gefordert [11]. Wissen zu SEQ-Master und SAP Basis hängt an einzelnen externen Personen; Übergabe muss vor Vertragsende stehen [12]. Das ist das größte Know-how-Risiko.
- Erfolgskriterien: kein Produktionsausfall, strikte Budgeteinhaltung, Cut-over termingerecht [13]. Geschäftsführung: keine Experimente, stabile Basis [14]. Key-User müssen eingebunden werden [15].
- DSGVO: Auftragsverarbeitungsvertrag vor erstem Datenzugriff [16]. Netzsegmentierung/TISAX-Readiness läuft 2026-10 bis 2027-12, Status Planung [20].
- Re-Tender-Bewertung nach Preis, Qualität, Referenzen, Personal [17]. 3C betreut Ferrostahl seit 2026 [18]. **Hinweis:** Die RfP nennt 3C „current provider“, die Bundles beschreiben 3C als neuen Anbieter mit Cut-over Anfang 2027 [18]. Im Kundenkontakt klären, welcher Stand gilt.

## 3. Kommerzielle Herleitung

- **Modell Lot A:** Festpreis je Meilenstein mit Abnahmekriterien; Risiko-Puffer 8–15 % [27]; Change Requests in 5 Arbeitstagen [27]. Erfolgsanteil 15–30 % at risk [30]. Die RfP verlangt mindestens 20 % auf R1, R3, R4. Wir liegen im dokumentierten Korridor am unteren Ende.
- **Modell Lot B:** Service mit SLA; Preisbasis dokumentiert über AppRun und ManagedCloud (Serviceleistung, Mengen- oder Usage-basiert bei ManagedCloud) [34][37]. Konkrete Summen fehlen, da keine Aufwandsschätzung vorliegt.
- **Tagessätze:** Blended EUR 650–1.050/Tag; Onshore Consultant EUR 900–1.250; Onshore Senior/Architect EUR 1.250–1.800 [33]. Standortmix (Offshore/Nearshore) fehlt in der Herleitung.
- **Freigaben** [32]: Deal Desk prüft Angebote über EUR 1 Mio. TCV und jede Abweichung von den Tagessatzbändern. Stufen: Deal Desk Lead bis EUR 5 Mio., Commercial Board bis EUR 25 Mio., darüber Executive Committee. **Der Gesamtwert ist noch nicht geschätzt; bei Umfang von Lot A plus B ist eine Deal-Desk-Prüfung wahrscheinlich.**
- **Nicht-Standard-Klauseln** brauchen Legal- und Finance-Freigabe [32]: Outcome-Baseline (R7), Haftungsdeckel, eventuell Gewährleistung nach R6 (Änderungen aus Dokumentationsmängeln).
- **Zahlungsziel** 30 Tage, Indexierung 2–5 % [31].
- **Vorschlag für Preisbildung (zu validieren):** Lot A Festpreis = Aufwand × Blended-Satz × (1 + 8–15 % Puffer). Lot B als Monatspauschale. Aufwand noch nicht geschätzt.

## 4. Risiken für 3C (Top 5)

| # | Risiko | Gegenmaßnahme | Beleg |
|---|---|---|---|
| 1 | R3 Downtime 4 h und Fallback 2 h liegen über unserer dokumentierten Praxis (Referenz: unter 30 h je Welle) | Abweichung offen ausweisen, Proben vorschlagen, Preiseffekt im Anhang | [23][24] |
| 2 | R10 Restore 2 h: Standard 4 h; AutonomousOps (Reifegrad 3/10) nur für freigegebene Runbook-Klassen | Abweichung, AutonomousOps nur als Pilot | [35][37][39] |
| 3 | R6: keine Change Requests für Dokumentationsmängel – 3C trägt Schätzrisiko im definierten Scope | Mängel in Baseline-Phase einpreisen; Risiko-Puffer 15 % | [27] |
| 4 | Oracle-zu-HANA-Datenbankmigration ist kein dokumentiertes 3C-Angebot; RISEPath deckt S/4-Konversion ab | Owner (RISEPath: Emeka Oyelaran) und Delivery-Lead bestätigen, bevor Lot A zugesagt wird | [21][25] |
| 5 | Erfolgsanteil 20 % auf Basis von OutcomeShare (Reifegrad 5/10); Baselines für Downtime fehlen beim Kunden | Pilotcharakter ausweisen; Baseline-Gate vor Erfolgsanteil; Legal/Finance | [30] |

Zusätzlich: Knowledge-Risiko (SEQ-Master, Basis) und Zeitkonflikt HANA-Termin [4][12].

## 5. Nicht an den Kunden

- Tagessatzbänder, Deal-Desk- und Freigabestufen, Risikoeinschätzungen oberhalb.
- Reifegrade 3/10 (AutonomousOps), 5/10 (OutcomeShare), 4/10 (Distill): In A nicht genannt. Im Kundengespräch nur als „Pilot“ bezeichnen.
- Owner-Namen: in A nicht genannt.
- Interne Quellenkarte C mit allen Belegen.
- Keine Inhalte aus vertraulichen Konzepten: Die Zugriffsrechte auf `account/ferrostahl` (public, internal) haben wir gesehen. Es gab keine confidential-Inhalte in unseren Treffern.

## 6. Lücken

- **Nicht dokumentiert:** LogiCore-Release (ECC oder S/4); Oracle-zu-HANA-Migrationsangebot; P1-Restore 2 h; Rückfall auf Oracle in 2 h; KI-Produktivitätsgewinn (R9); Namen für zwei Personen je Bereich (R5); Standort-Mix.
- **Fehlende Bundles:** keines zwingend. `portfolio/cloud` ist verbunden, wurde aber nicht zitiert. `portfolio/robotics`, `portfolio/web`, `account/alutech` sind nicht verbunden und für diesen Fall nicht nötig.
- **Owner zum Fragen (aus den Bundles):** Oliver Brennan (FixedScope), Emeka Oyelaran (RISEPath), Vikram Choudhary (AppRun), Rosa Imbriani (ManagedCloud), Ayesha Siddiqui (AutonomousOps), Felix Ostermann (OutcomeShare), Franziska Lechner (CleanCore), Beatrice Whitmore (Commercial Portfolio).
