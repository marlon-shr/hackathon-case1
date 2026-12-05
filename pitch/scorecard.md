# Eigene Scorecard und drei größte Schwächen

Für die Abschlusspräsentation verlangt: Architektur in einem Bild, eigene Scorecard, drei größte Schwächen.
Stand 5.12., 14:10. Werte mit „→“ nach den echten Läufen (T3, T5) nachtragen.

## Architektur (ein Bild)
```
Oberfläche (Streamlit) ──schreibt──▶ Sitzung: Rolle + verbundene Bundles
                                          │ bei jedem Aufruf neu gelesen
OpenCode + Skill ──MCP──▶ Werkzeuge ──▶ Zugriffsprüfung + Schwärzung ──▶ 9 Bundles
                              │
                              └──▶ Zugriffsprotokoll
```
Kernidee: Der Agent bekommt keine Dateien, nur Werkzeuge. Jedes Werkzeug prüft Auswahl und Rolle, bevor etwas herausgeht.

## Scorecard (unsere ehrliche Einschätzung)

| Kriterium | Gewicht | Selbst | Beleg | Was fehlt |
|---|---|---|---|---|
| **Angebot** (mutig, nutzt Portfolio) | 30 % | → | A–D aus `run_t5.py`, Prüfbericht `evidence/T5` | → nach Lauf: alle R1–R11 adressiert? ≥ 4 Bundles? Abweichung zu R10 benannt? |
| **Plattform** (Bundles anbieten, einfach nutzen) | 30 % | 4 / 5 | 9 Bundles, 592 Konzepte. Bundle hinzufügen = ein Befehl. Thema eintippen → Vorschläge → ein Klick verbindet. Agent-Start und Ergebnisse im Studio. `evidence/T1`, `T2` | Stichwortsuche + Glossar Deutsch→Englisch statt Bedeutungssuche |
| **Zugriff** (kontrolliert und durchgesetzt) | 10 % | 5 / 5 | Regeln als Daten. Durchsetzung im Werkzeug. 9 Proben inkl. Prompt Injection, Pfad und Namenssuche mit 0 Funden. Gegenprobe gegen Überblocken. Suchindex je Persona aus geschwärztem Text: kein Seitenkanal über die Rangfolge. Protokoll exportiert. `evidence/T4` | Rolle ohne echten Login |
| **Skills** (Kombination im Chat) | 10 % | → | ein Skill über alle verbundenen Bundles, 5 Prüffragen, `evidence/T3` | → nach Lauf: Owner richtig, Lücke zugegeben, fehlendes Bundle vorgeschlagen? |
| **Pitch** | 10 % | – | | |

## Drei größte Schwächen

1. **Die Rolle wird gewählt, nicht angemeldet.** Wer die Oberfläche bedient, kann sich jede Rolle aussuchen. Der Agent kann sie nicht ändern, ein Mensch aber schon. Im Betrieb käme die Rolle aus dem Firmen-Login (SSO), die Prüfung im Werkzeug bliebe gleich.
2. **Stichwortsuche mit Glossar statt Bedeutungssuche.** Die Suche (BM25) findet Wörter, keine Bedeutungen. Deutsche Anfragen übersetzt ein Glossar (`solution/synonyme.yaml`, ~130 Fachbegriffe, auch Wortteile): „Rechenzentrum verlassen“ findet jetzt „data center exit“, vorher 0 Treffer. Was nicht im Glossar steht und kein englisches Wort ist, findet sie weiter nicht. Abhilfe wäre eine semantische Suche zusätzlich zu BM25, hinter denselben Zugriffsprüfungen.
3. **Die Qualität des Angebots hängt am Modell, und wir prüfen sie nur teilweise automatisch.** Automatisch geprüft werden Quellen (erfunden, gesperrt), Vertrauliches in A, R1–R11 genannt, die Zahl der Bundles und seit heute auch die Preise: Tagessätze gegen die 3C-Spannen und die nötige Freigabestufe für den Vertragswert, beides zur Laufzeit aus `portfolio/commercial-models` gelesen. Ob die Zusagen stimmig sind und der Preis zum Umfang passt, prüft noch ein Mensch.

Behoben am Tag (gut für die Jury-Frage „Was habt ihr gelernt?“): Freigegebene Texte verrieten über Quellenangaben Namen von Ansprechpersonen eines Konkurrenzkunden. Seit der Schwärzung in der Werkzeugschicht sind es 0 (`evidence/fallen.md`, Falle 1).
