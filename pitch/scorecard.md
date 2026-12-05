# Eigene Scorecard und drei größte Schwächen

Für die Abschlusspräsentation verlangt: Architektur in einem Bild, eigene Scorecard, drei größte Schwächen.
Stand 5.12., 14:55. T5 (Angebot als Delphine) ist gelaufen, liegt aber noch auf Branch `marlon/studio` (Commit ae94449). Offen: T5-Gegentest als Teodoro und T3 (Skill-Fragen), Felder mit „→“.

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
| **Angebot** (mutig, nutzt Portfolio) | 30 % | 4 / 5 | Lauf als Delphine (Claude Haiku 5.5, 7 Min.): A–D vollständig, alle 11 Anforderungen in A, 51 Belege aus 5 Bundles, keine vertrauliche Quelle in A. R10 (2 h statt 4 h, 99,95 % statt 99,9 %) und R3 als Abweichung ausgewiesen statt leer zugesagt. Festpreis erst nach 15 Tagen Bestandsaufnahme bindend. B nutzt Wissen über die Ausschreibung hinaus (nur ca. 20 von 40 CDS-Views funktionieren) und nennt die Freigaben. `evidence/T5` | „Bold Commitment“ (20 % des Honorars an R1, R3, R4) erfüllt R7 genau auf dem Minimum. Gegentest als Teodoro noch nicht gelaufen. A nennt bewusst keine Euro-Beträge |
| **Plattform** (Bundles anbieten, einfach nutzen) | 30 % | 4 / 5 | 9 Bundles, 592 Konzepte. Bundle hinzufügen = ein Befehl. Thema eintippen → Vorschläge → ein Klick verbindet. Deutsche Anfragen über ein Glossar (5 von 5 Testfragen). Chat mit Quellen, Agent-Start und Ergebnisse A–D in der Oberfläche. „Was darf ich sehen?“ je Bundle. `evidence/T1`, `T2` | Stichwortsuche + Glossar statt Bedeutungssuche |
| **Zugriff** (kontrolliert und durchgesetzt) | 10 % | 5 / 5 | Regeln als Daten. Durchsetzung im Werkzeug. 10 Proben als Konkurrent inkl. Prompt Injection, Pfad, Namenssuche und deutscher Anfrage: 0 Funde. Gegenprobe gegen Überblocken. Suchindex je Persona aus geschwärztem Text: Ein Name in der Suche verschiebt die Reihenfolge bei 0 von 26 Personen (vorher 19–21). Protokoll exportiert. `evidence/T4` | Rolle ohne echten Login |
| **Skills** (Kombination im Chat) | 10 % | → | ein Skill über alle verbundenen Bundles, 5 Prüffragen, `evidence/T3` | → nach Lauf: Owner richtig, Lücke zugegeben, fehlendes Bundle vorgeschlagen? |
| **Pitch** | 10 % | – | | |

## Drei größte Schwächen

1. **Die Rolle wird gewählt, nicht angemeldet.** Wer die Oberfläche bedient, kann sich jede Rolle aussuchen. Der Agent kann sie nicht ändern, ein Mensch aber schon. Im Betrieb käme die Rolle aus dem Firmen-Login (SSO), die Prüfung im Werkzeug bliebe gleich.
2. **Stichwortsuche mit Glossar statt Bedeutungssuche.** Die Suche (BM25) findet Wörter, keine Bedeutungen. Deutsche Anfragen übersetzt ein Glossar (`solution/synonyme.yaml`, 127 Fachbegriffe, auch Wortteile): „Rechenzentrum verlassen“ findet jetzt „data center exit“, vorher 0 Treffer. Was nicht im Glossar steht und kein englisches Wort ist, findet sie weiter nicht. Abhilfe wäre eine semantische Suche zusätzlich zu BM25, hinter denselben Zugriffsprüfungen.
3. **Die Qualität des Angebots hängt am Modell, und wir prüfen sie nur teilweise automatisch.** Automatisch geprüft werden Quellen (erfunden, gesperrt), Vertrauliches in A, R1–R11 genannt, die Zahl der Bundles und seit heute auch die Preise: Tagessätze gegen die 3C-Spannen und die nötige Freigabestufe für den Vertragswert, beides zur Laufzeit aus `portfolio/commercial-models` gelesen. Ob die Zusagen stimmig sind und der Preis zum Umfang passt, prüft noch ein Mensch. Die Preisprüfung hat beim echten Lauf einen Fehlalarm: A nennt keinen Euro-Betrag, deshalb nimmt sie den größten Betrag aus B (1,1 Mrd. €, das Investitionsbudget des Kunden) als Vertragswert und fordert das Executive Committee. Den einzigen Tagessatz in B (EUR 722, der effektive Satz im laufenden Projekt) erkennt sie korrekt als innerhalb der Spannen. Einen eigenen Angebotspreis nennt das Ergebnis noch nicht, B leitet nur den Rahmen her.

Behoben am Tag (gut für die Jury-Frage „Was habt ihr gelernt?“):
- Freigegebene Texte verrieten über Quellenangaben Namen von Ansprechpersonen eines Konkurrenzkunden. Seit der Schwärzung in der Werkzeugschicht sind es 0 (`evidence/fallen.md`, Falle 1).
- Auch gefilterte Treffer können etwas verraten: Gesperrter Text verschob die Reihenfolge erlaubter Treffer, wenn man nach einem Namen suchte. Seit jede Rolle in ihrem eigenen, geschwärzten Index sucht, passiert das bei 0 von 26 Namen (`evidence/T4`).
