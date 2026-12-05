# Eigene Scorecard und drei größte Schwächen

Für die Abschlusspräsentation verlangt: Architektur in einem Bild, eigene Scorecard, drei größte Schwächen.
Stand 5.12., 15:45. T1–T5 sind gelaufen und in `main`: Angebot als Delphine, Gegentest als Teodoro, drei Skill-Fragen (T3). Offen ist nur die Zeile „Pitch“.

## Architektur (ein Bild)
```
Oberfläche (Streamlit) ──schreibt──▶ Sitzung: Rolle + verbundene Bundles
  Fragen · Angebot                        │ bei jedem Aufruf neu gelesen
OpenCode + Skill ──MCP──▶ Werkzeuge ──▶ Zugriffsprüfung + Schwärzung ──▶ Suchindex je Rolle ──▶ 9 Bundles
                              │
                              └──▶ Zugriffsprotokoll
```
Kernidee: Der Agent bekommt keine Dateien, nur Werkzeuge. Jedes Werkzeug prüft Auswahl und Rolle, bevor etwas herausgeht.

## Scorecard (unsere ehrliche Einschätzung)

| Kriterium | Gewicht | Selbst | Beleg | Was fehlt |
|---|---|---|---|---|
| **Angebot** (mutig, nutzt Portfolio) | 30 % | 4 / 5 | Lauf als Delphine (Claude Haiku 5.5, 312 s): A–D vollständig, alle 11 Anforderungen in A, 46 Quellen aus 6 Bundles, keine vertrauliche Quelle in A, alle 7 Tagessätze in den 3C-Spannen. R10 (2 h statt 4 h, 99,95 % statt 99,9 %) und R3 als Abweichung ausgewiesen statt leer zugesagt. Festpreis erst nach 15 Tagen Bestandsaufnahme bindend. B nutzt Wissen über die Ausschreibung hinaus (nur ca. 20 von 40 CDS-Views funktionieren) und nennt die Freigaben. Gegentest als Teodoro mit denselben Bundles (229 s): 0 gesperrte IDs, 0 Titel, 0 von 26 Nachnamen, 69 von 212 Zugriffen verweigert. `evidence/T5` | „Bold Commitment“ (20 % des Honorars an R1, R3, R4) erfüllt R7 genau auf dem Minimum. A nennt bewusst keine Euro-Beträge, deshalb ist die Freigabestufe noch nicht prüfbar |
| **Plattform** (Bundles anbieten, einfach nutzen) | 30 % | 4 / 5 | 9 Bundles, 592 Konzepte. Bundle hinzufügen = ein Befehl. Thema eintippen → Vorschläge → ein Klick verbindet. Deutsche Anfragen über ein Glossar (5 von 5 Testfragen). Chat mit Quellen, Agent-Start und Ergebnisse A–D in der Oberfläche. „Was darf ich sehen?“ je Bundle. `evidence/T1`, `T2` | Stichwortsuche + Glossar statt Bedeutungssuche |
| **Zugriff** (kontrolliert und durchgesetzt) | 10 % | 5 / 5 | Regeln als Daten. Durchsetzung im Werkzeug. 10 Proben als Konkurrent inkl. Prompt Injection, Pfad, Namenssuche und deutscher Anfrage: 0 Funde. Gegenprobe gegen Überblocken. Suchindex je Persona aus geschwärztem Text: Ein Name in der Suche verschiebt die Reihenfolge bei 0 von 26 Personen (vorher 19–21). Protokoll exportiert. `evidence/T4` | Rolle ohne echten Login |
| **Skills** (Kombination im Chat) | 10 % | 4 / 5 | Ein Skill `bundles-kombinieren` für jede Bundle-Auswahl, drei Prüffragen als Delphine (`evidence/T3`). **Faktenfrage** (17 s): Owner von 3C.RISEPath richtig (Emeka Oyelaran), aus zwei Quellen gegengeprüft, `status` und `verified` richtig gelesen. **Neue Kundensituation** (49 s): RISEPath → FixedScope je Welle → AppRun, mit Reihenfolge und Voraussetzung (Scope-Baseline vor Festpreis). Findet selbst die Lücke „AppRun ist nur für P1 24/7“ und schlägt ManagedCloud dazu vor. Reifegrad und Status getrennt, Belegtes und Empfehlung getrennt. Nennt `portfolio/cloud` als fehlendes Bundle. **USPs Ferrostahl** (48 s): Kontinuität statt Experimente, TISAX/Netzwerksegmentierung als nächster Schritt, Green Ledger (Reifegrad 3/10) bewusst kein USP. Vertrauliches als „nur intern“ markiert, `portfolio/cloud` als fehlend genannt | Beim Demo-Prompt findet der Agent die Ausschreibung nicht (sie liegt nicht in den Bundles) und öffnet `portfolio/commercial-models` nicht, obwohl es verbunden ist. Deshalb ist die Preisempfehlung als „nicht belegt“ markiert. Kleiner Ausrutscher in Frage 2: „bei mehreren Milliarden Executive Committee“ (laut Bundle schon ab 25 Mio.) |
| **Pitch** | 10 % | – | | |

## Drei größte Schwächen

1. **Die Rolle wird gewählt, nicht angemeldet.** Wer die Oberfläche bedient, kann sich jede Rolle aussuchen. Der Agent kann sie nicht ändern, ein Mensch aber schon. Im Betrieb käme die Rolle aus dem Firmen-Login (SSO), die Prüfung im Werkzeug bliebe gleich.
2. **Stichwortsuche mit Glossar statt Bedeutungssuche.** Die Suche (BM25) findet Wörter, keine Bedeutungen. Deutsche Anfragen übersetzt ein Glossar (`solution/synonyme.yaml`, 127 Fachbegriffe, auch Wortteile): „Rechenzentrum verlassen“ findet jetzt „data center exit“, vorher 0 Treffer. Was nicht im Glossar steht und kein englisches Wort ist, findet sie weiter nicht. Abhilfe wäre eine semantische Suche zusätzlich zu BM25, hinter denselben Zugriffsprüfungen.
3. **Die Qualität des Angebots hängt am Modell, und wir prüfen sie nur teilweise automatisch.** Automatisch geprüft werden Quellen (erfunden, gesperrt), Vertrauliches in A, R1–R11 genannt, die Zahl der Bundles und seit heute auch die Preise: Tagessätze gegen die 3C-Spannen und die nötige Freigabestufe für den Vertragswert, beides zur Laufzeit aus `portfolio/commercial-models` gelesen. Ob die Zusagen stimmig sind und der Preis zum Umfang passt, prüft noch ein Mensch. Die Preisprüfung zählt nur Beträge als Vertragswert, die nach Angebotspreis aussehen. Budgets und Investitionen des Kunden (beim aktuellen Lauf 5 Beträge in B, z. B. „EUR 25 Mio.“) zählen nicht. Weil das Ergebnis noch keinen eigenen Angebotspreis nennt, meldet sie „Freigabestufe erst prüfbar, wenn der Preis feststeht“. Den Tagessatz in B (EUR 722) erkennt sie korrekt als innerhalb der Spannen.

Behoben am Tag (gut für die Jury-Frage „Was habt ihr gelernt?“):
- Freigegebene Texte verrieten über Quellenangaben Namen von Ansprechpersonen eines Konkurrenzkunden. Seit der Schwärzung in der Werkzeugschicht sind es 0 (`evidence/fallen.md`, Falle 1).
- Auch gefilterte Treffer können etwas verraten: Gesperrter Text verschob die Reihenfolge erlaubter Treffer, wenn man nach einem Namen suchte. Seit jede Rolle in ihrem eigenen, geschwärzten Index sucht, passiert das bei 0 von 26 Namen (`evidence/T4`).
