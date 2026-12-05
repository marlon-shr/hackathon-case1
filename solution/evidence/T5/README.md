# T5 · Angebot für die Ausschreibung

Geprüft am 05.12.2026 14:55 mit `evidence/run_t5.py` (automatisch). Ausschreibung: `challenge/ferrostahl-rfp.md`.

## Lauf als Delphine Achterberg (Bid Manager Ferrostahl)

Modell: `openrouter/anthropic/claude-haiku-5.5` · Dauer: 408 s · verbundene Bundles: `account/ferrostahl`, `portfolio/ai`, `portfolio/cloud`, `portfolio/commercial-models`, `portfolio/operations`, `portfolio/sap`

| Ergebnis | Datei | vorhanden |
|---|---|---|
| A | [A-praesentation.html](delphine-achterberg/A-praesentation.html) | ja |
| B | [B-bid-note.md](delphine-achterberg/B-bid-note.md) | ja |
| C | [C-quellenkarte.md](delphine-achterberg/C-quellenkarte.md) | ja |
| D | [D-denkschritte.md](delphine-achterberg/D-denkschritte.md) | ja |

### Automatische Prüfung

| Prüfung | Ergebnis | Details |
|---|---|---|
| Alle vier Ergebnisse A–D erzeugt | bestanden |  |
| Mindestens 4 Bundles belegt | bestanden | 5: `account/ferrostahl`, `portfolio/ai`, `portfolio/commercial-models`, `portfolio/operations`, `portfolio/sap` |
| Jede zitierte Quelle existiert | bestanden | 51 Quellen, unbekannt: – |
| Nur erlaubte Quellen zitiert | bestanden | – |
| Alle 11 Anforderungen in A adressiert (ID genannt) | bestanden | fehlen: – |
| Keine vertrauliche Quelle in A (Kundenpräsentation) | bestanden | – |

### Preise und Freigaben (Spannen und Stufen aus `portfolio/commercial-models`, zur Laufzeit gelesen)

- bestanden: Der Tagessatz liegt in den 3C-Spannen (EUR 300–1.800/Tag, portfolio/commercial-models:overview/commercial-principles).
- Hinweis: Kein Angebotspreis genannt, die Freigabestufe ist erst prüfbar, wenn der Preis feststeht. 10 Beträge in B sind Budgets oder Kontext des Kunden und zählen nicht als Vertragswert (z. B. „EUR 2,1 Mio.“, „EUR 1,8 Mio.“, „EUR 0,4 Mio.“).

Von Hand zu prüfen: Stimmigkeit der Zusagen, Nutzung von Ferrostahls Lage über den RfP-Text hinaus (steht in B).

## Gegentest als Teodoro Landvik (Bid Manager AluTech)

**Noch nicht gelaufen.** In `evidence/T5/teodoro-landvik/` liegen keine Ausgaben und kein Mitschnitt. Starten mit `python solution/evidence/run_t5.py --nur teodoro-landvik`.
