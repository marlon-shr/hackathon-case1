# Übergabe an Marlon: T5- und T3-Lauf (Stand 5.12., nachmittags)

Kurz: In `main` sind seit deinem Logo-Merge vier neue Funktionen. Jetzt fehlen die echten Läufe T5 und T3 mit dem OpenRouter-Modell. Die macht am besten du, weil dein Key eingerichtet ist.

## 1. Neu in `main`

| Funktion | Wo | Was du davon merkst |
|---|---|---|
| **Chat** | mittlere Spalte, Reiter „Fragen“ (`ui/chat.py`) | Fragen an den Agenten direkt in der Oberfläche, Quellen per Klick öffnen, Rückfragen kennen das Gespräch. Dein Angebots-Teil liegt unverändert im Reiter „Angebot“. Die Persona ist gesperrt, solange eine Chat-Antwort läuft. |
| **„Was darf ich sehen?“** | Kopfzeile rechts (`ui/rechte.py`) | Rechte der Persona je Bundle, gesperrte Konzepte nach Grund gezählt |
| **Deutsche Suche** | `synonyme.yaml`, `kb/registry.py` | „Rechenzentrum verlassen“ findet jetzt „data center exit“ (vorher 0 Treffer). Englische Suchen bleiben gleich. |
| **Preisprüfung** | `ui/preise.py`, Aufruf in deinem `ui/check.py` (3 Zeilen) | Studio-Prüfung und T5-Bericht prüfen Tagessätze gegen die 3C-Spannen und die nötige Freigabestufe für den Vertragswert. Die Werte kommen zur Laufzeit aus `portfolio/commercial-models`. |

Getestet: Die Oberfläche läuft ohne Fehler, ein echter Chat-Lauf hat funktioniert, und als Teodoro gab es mit deutschen Suchen 0 Lecks.
**Bitte einmal im Browser anklicken** (das konnte ich nicht testen): eine Quelle aus einer Chat-Antwort öffnen, und das Fenster „Was darf ich sehen?“ (Breite, Lesbarkeit).

## 2. Was du jetzt tun musst

```bash
git checkout main && git pull
source .venv/bin/activate            # wichtig: sonst findet OpenCode die Bundle-Werkzeuge nicht
pip install -r requirements.txt      # keine neuen Pakete, schadet aber nicht
```
`.env` braucht `OPENROUTER_API_KEY` und `LLM_MODEL` (OpenRouter-Format `anbieter/modell`). Die Skripte setzen `openrouter/` selbst davor.

**T5: Angebot + Gegentest (30 % der Punkte), etwa 10–25 Minuten je Lauf**
```bash
python solution/evidence/run_t5.py
```
- Lauf als Delphine: A–D nach `evidence/T5/delphine-achterberg/`
- Gegentest als Teodoro mit derselben Bundle-Auswahl
- Prüfbericht `evidence/T5/README.md`, jetzt mit Abschnitt „Preise und Freigaben“
- Das Skript setzt Persona und Bundles selbst. Arbeite deshalb währenddessen nicht in der Oberfläche. Danach stellt es die alte Sitzung wieder her.
- Nur ein Lauf: `--nur delphine-achterberg`. Nur den Bericht neu schreiben: `--nur-pruefen`.

**T3: Skill-Fragen (10 %), danach oder parallel in einem zweiten Terminal**
```bash
python solution/evidence/run_t3.py
```
Fünf Fragen als Delphine, darunter USPs/Strategie, „Who owns 3C.RISEPath?“, Lücke zugeben und fehlendes Bundle nennen. Der Bericht landet in `evidence/T3/README.md`.

## 3. Danach

1. Prüfberichte lesen. Alles mit **NICHT bestanden** oder „Hinweis“ an Jona geben, besonders:
   - Gegentest: Funde > 0 wären ein Leck, das ist die harte Linie der Aufgabe.
   - Preise: Tagessatz außerhalb der Spanne oder fehlende Freigabestufe in B.
   - R1–R11 nicht alle in A, weniger als 4 Bundles.
2. `evidence/T3/`, `evidence/T5/` und `solution/ausgaben/` auf deinem Branch committen und in `main` mergen.
3. In der README unter „Quellen & Hilfsmittel → Modelle in der Lösung“ das genutzte Modell eintragen.
4. In `pitch/scorecard.md` die Felder mit „→“ (Angebot, Skills) mit den echten Ergebnissen füllen.

Feature-Freeze ist um 18:30, ab dann nur noch Fehler beheben, `/demo-check` und Pitch.
