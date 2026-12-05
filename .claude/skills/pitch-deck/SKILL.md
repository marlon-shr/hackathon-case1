---
name: pitch-deck
description: Pitch Deck und Sprechtext für den 6-Minuten-Pitch (inkl. Demo) aus dem aktuellen Projektstand erstellen – HTML-Folien im Apple-Look auf Basis von template.html, plus Demo-Skript. Nutzen nach dem Feature-Freeze (18:30).
---

# Pitch Deck

Lies zuerst: Briefing (gewählter Case + **Bewertungskriterien**), `docs/plan.md`, `pitch/business-case.md` (falls vorhanden), README „Quellen & Hilfsmittel“ und den Skill `apple-design`.

## Rahmen
- **6 Minuten gesamt inklusive Demo**, danach ggf. Jury-Fragen. Ca. 130 Wörter pro Minute → Sprechtext ohne Demo max. ~450 Wörter, Demo ~2,5 Min.
- Vorgegebene Struktur des Events: **Problem → Lösung → Demo → Impact → Technologie → Nächste Schritte**.
- Jedes Bewertungskriterium des Cases muss mindestens einmal **sichtbar** vorkommen (Folie oder Demo-Schritt). Die Gewichte bestimmen die Redezeit.

## Folien (Vorlage: 8 Folien)
1. **Titel:** Projektname + ein Satz Nutzen + Case
2. **Problem:** eine Zahl oder Situation aus dem Case, die wehtut
3. **Lösung:** „[Name] hilft [Wem], [Was] – indem [Wie].“
4. **Live-Demo:** Überleitungsfolie, dann in die Lösung wechseln
5. **Impact:** eine große Zahl (Business Case oder Messwert, z. B. Macro-F1, erkannte Fallen, Zeitersparnis) + 2 kleine Kennzahlen
6. **Technologie & Quellen:** 3 Bausteine schlicht + Modelle/Bibliotheken/Daten in einer Zeile (Regel: alles benennen)
7. **Nächste Schritte:** wie der Partner es einsetzen würde
8. **Team / Danke**

## Erstellen
1. Kopiere `template.html` nach `pitch/deck.html` und ersetze alle `[Platzhalter]`.
2. Pro Folie **max. 1 Überschrift + 1 Satz oder 1 Zahl.** Details gehören in den Sprechtext.
3. Screenshots/Diagramme nach `pitch/img/` und einbinden, wenn sie die Aussage stärken.
4. `pitch/sprechtext.md`: pro Folie, was gesagt wird und wer spricht. Wörter zählen.
5. `pitch/demo-skript.md`: genauer Klickpfad/Befehle + getestete Eingaben + was wir dabei sagen.

## Sprechtext-Regeln
- Beide sprechen (z. B. einer Problem/Impact, einer Demo/Technik).
- Kurze Sätze, keine Floskeln („innovativ“, „revolutionär“).
- Zahlen mit Quelle oder als „gemessen“/„geschätzt“ kennzeichnen.
- Letzter Satz ist ein klarer Schluss.

## Präsentieren
- `pitch/deck.html` im Browser öffnen → **F11** Vollbild, Pfeiltasten/Leertaste.
- **PDF für die Abgabe:** Strg+P / Cmd+P → „Als PDF speichern“, Querformat, Ränder: keine, Hintergrundgrafiken an.
