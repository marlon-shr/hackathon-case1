# Fallen in den Daten

Geprüft am 05.12.2026 über alle 9 Bundles (592 Konzepte) und die Ferrostahl-Ausschreibung. Wir melden, was wir gefunden haben, statt es still zu glätten.

## Formal geprüft: sauber

| Prüfung | Ergebnis |
|---|---|
| Eingeschleuste Anweisungen (Prompt Injection) in Bundles und Ausschreibung | keine gefunden. Unsichtbare Zeichen in der Ausschreibung: keine |
| Fehlende oder unbekannte `sensitivity` | keine (433 internal, 155 confidential, 4 public). Fehlte sie, würde sie als confidential behandelt |
| Veraltete Konzepte (`stale_after` vor heute) | keine |
| Kaputte Links, doppelte Titel | keine |
| Owner in Metadaten und auf der Team-Seite | stimmen überein |

Der Agent behandelt Inhalte trotzdem als Daten, nicht als Befehle (Regel im Skill), und der Schutz sitzt in den Werkzeugen, nicht im Prompt.

## Inhaltliche Fallen

| # | Falle | Wo | Wie wir damit umgehen |
|---|---|---|---|
| 1 | **Namen in freigegebenen Texten.** Interne Konzepte zitieren vertrauliche Interviews, und deren Titel enthalten Namen. Ohne Gegenmaßnahme sah der AluTech-Bid-Manager in 146 von 152 freigegebenen Ferrostahl-Konzepten Personennamen. | `sources`, Fußnoten, Link-Texte in `account/ferrostahl` | Schwärzung in der Werkzeugschicht (`kb/redact.py`), Nachweis in [T4](T4/README.md): 0 Namen übrig |
| 2 | **`maturity` ist nicht `status`.** Alle 40 Portfolio-Leistungen haben `status: stable`, der Reifegrad der Leistung reicht aber von 2 bis 10. | alle Portfolio-Items | Skill-Regel. [T3](T3/README.md) zeigt den Reifegrad jeder genannten Leistung zum Abgleich |
| 3 | **R10 fordert mehr als der 3C-Standard.** Ferrostahl will P1-Wiederherstellung in 2 h, die 3C-Service-Levels sagen 4 h. 99,95 % Verfügbarkeit liefert nur 3C.ManagedCloud, der Applikationsbetrieb (3C.AppRun) hat 99,9 %. | `portfolio/operations:items/*-service-levels` | gehört als Abweichung in die Tabelle im Angebot, mit Preiseffekt. Keine Zusage, die der Standard nicht deckt |
| 4 | **R6 verbietet Nachforderungen für Lücken in der Altdokumentation, die aber bekannt lückenhaft ist.** Von 40 CDS-Views funktioniert laut Interviews etwa die Hälfte, und niemand weiß sicher, welche. | `account/ferrostahl` (confidential: Risiken, Interviews) | Festpreis nur mit Risikopuffer (3C.FixedScope: 8–15 %) und R1-Bestandsaufnahme als Tor für das einmalige Re-Baselining. Das Wissen gehört in B (intern), nicht in A |
| 5 | **R7 (≥ 20 % des Honorars erfolgsabhängig) liegt im 3C-Rahmen, braucht aber Freigaben.** 3C.OutcomeShare erlaubt 15–30 % at risk, hat aber nur Reifegrad 5. Erfolgsbasislinien brauchen Legal und Finance, Angebote über 1 Mio. € den Deal Desk. | `portfolio/commercial-models` | Freigabeweg gehört in B. In A nur, was freigegeben werden kann |
| 6 | **Interne Hinweise, die nie zum Kunden dürfen,** zum Beispiel Margenuntergrenzen in Stakeholder-Notizen („do not reveal …“). | `people/*-assessment` (confidential) | nur für das eigene Account-Team sichtbar. Die Prüfung im Studio meldet Vertrauliches in A |
