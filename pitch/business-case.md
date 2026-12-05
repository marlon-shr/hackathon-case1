# Business Case

**Ein Satz für den Pitch:** Spart 3C pro Ausschreibung rund 50 Stunden, davon 30 Expertenstunden. Bei 60 Ausschreibungen im Jahr sind das ca. 3.200 Stunden bzw. rund 340.000 € pro Jahr, und eine volle Expertenstelle wird frei für Kundenarbeit.

Vom Partner gab es keine Zahlen. Alle Werte sind **unsere Annahmen** (Standardsätze, eher vorsichtig) und stehen offen da, damit man sie in der Fragerunde ersetzen kann.

## Heute und mit unserer Lösung

Aus der Aufgabe: Heute holt der Vertrieb bei jeder Ausschreibung viele Experten in einen Raum, um herauszufinden, welche Leistungen passen und was dem Kunden wichtig ist. Experten sind knapp, die Zeit ist kurz (Ferrostahl: 2 Wochen bis zur Abgabe).

Gerechnet wird bis zum **ersten belastbaren Entwurf** (Präsentation + interne Bid Note mit Belegen). Ausarbeitung, Preiskalkulation und Freigaben danach bleiben gleich und sind nicht mitgerechnet.

| Schritt | Heute: Bid Manager | Heute: Experten (5) | Mit uns: Bid Manager | Mit uns: Experten (5) |
|---|---|---|---|---|
| Klären, welche Leistungen passen (Workshop) | 3 h | 5 × 3 h | 1 h: Bundles wählen, Agent starten | – |
| Wissen zusammentragen (Rückfragen, Dokumente suchen) | 12 h | 5 × 4 h | – (Agent arbeitet ca. 7 Min., gemessen im Lauf T5: 408 s) | – |
| Erster Entwurf Präsentation und Bid Note | 16 h | – | 8 h: Entwurf überarbeiten | – |
| Fachprüfung, Mensch zeichnet ab | – | – | 2 h | 5 × 1,5 h |
| Belege prüfen, Vertrauliches aussortieren | 6 h | 2 h | 2 h: Stichprobe, Rest prüft das Studio | – |
| **Summe** | **37 h** | **37 h** | **13 h** | **7,5 h** |

## Rechnung

| | Annahme | Wert |
|---|---|---|
| Stundensatz Bid Manager | Fachkraft, interne Vollkosten | 90 €/h |
| Stundensatz Experte | Experte, interne Vollkosten | 120 €/h |
| Aufwand je Ausschreibung heute | 37 h × 90 € + 37 h × 120 € | 74 h · 7.770 € |
| Aufwand je Ausschreibung mit uns | 13 h × 90 € + 7,5 h × 120 € | 20,5 h · 2.070 € |
| **Ersparnis je Ausschreibung** | | **53,5 h · 5.700 €** |
| Ausschreibungen pro Jahr | 3C ist fiktiv; Annahme 5 pro Monat | 60 |
| **Ersparnis pro Jahr** | 53,5 h × 60 | **3.210 h · 342.000 €** |
| davon Expertenstunden | 29,5 h × 60 = 1.770 h bei 1.760 h je Stelle | **≈ 1 Stelle** |

**KI-Kosten je Lauf:** → nach den echten Läufen aus der OpenRouter-Abrechnung eintragen. Zur Einordnung: Selbst 50 € je Lauf wären unter 1 % der Ersparnis je Ausschreibung.
**Betrieb:** eine kleine Python-Anwendung ohne Datenbank, Bundles bleiben Markdown-Ordner der Teams. Kein eigener Server für das Modell nötig.

## Was nicht in Euro steckt
- **Schneller beim Kunden:** erster Entwurf am selben Tag statt nach Tagen des Wartens auf Expertentermine. Bleibt mehr Zeit für den „Bold Commitment“.
- **Jede Aussage belegt:** Quellenkarte zu jeder Behauptung. Weniger Risiko, Zusagen zu machen, die das Portfolio nicht deckt (z. B. R10: 2 h statt der 4 h im 3C-Standard, siehe `solution/evidence/fallen.md`).
- **Kein Leck:** Wer für einen Konkurrenzkunden arbeitet, sieht nichts Vertrauliches. Jeder Zugriff steht im Protokoll (DSGVO, Kundenvertrauen).
- **Wissen bleibt:** Was im Kopf einzelner Experten steckt, wird über die Bundles wiederverwendbar.

## Einführung
1. **Pilot (4 Wochen):** ein Account-Team, die Portfolio-Bundles, 3–5 echte Ausschreibungen parallel zum heutigen Weg. Stunden messen und die Annahmen oben ersetzen.
2. **Anbindung:** Rolle aus dem Firmen-Login (SSO) statt Auswahl in der Oberfläche. Teams registrieren ihre Bundles selbst (ein Eintrag in `registry.yaml`).
3. **Rollout:** alle Account-Teams. Policy pflegt die Rechtsabteilung als Datei, ohne Entwickler.
