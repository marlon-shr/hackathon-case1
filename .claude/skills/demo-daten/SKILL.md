---
name: demo-daten
description: Realistische Beispiel- und Testdaten passend zum Case erzeugen (CSV, Excel, PDFs, E-Mails, Tickets ...) – wenn Daten fehlen oder um Wiederverwendbarkeit und Fallen-Erkennung mit weiteren Datensätzen zu beweisen.
---

# Demo-Daten erzeugen

Lies zuerst `.claude/skills/challenge-briefing/briefing.md`.

## Regeln
- Daten müssen **zur Branche des Partners passen** (Fachbegriffe, realistische Werte, deutsche Namen/Adressen/Formate).
- **Rein fiktiv:** keine echten Personen, Firmen-Interna oder echten Kundendaten.
- Bewusst ein paar **interessante Fälle** einbauen, die in der Demo gut wirken (Ausreißer, Fehler, Dringendes), und dokumentieren, welche das sind.
- Reproduzierbar: per Python-Skript `data/generate.py` mit festem Zufalls-Seed erzeugen.
- Ablage in `data/`. Vertrauliche Originaldaten des Partners nur in `data/private/` (wird nicht committet).

## Für die Cases besonders wichtig
- **Case 3:** 2–3 **zusätzliche, andersartige Tabellen** (andere Spalten, Klassen, Größe, fehlende Werte, Klassenungleichgewicht) erzeugen oder freie Datensätze nutzen (z. B. aus scikit-learn), um zu zeigen, dass der Workflow **ohne Anpassung** auf neuen Daten läuft. Quelle in der README nennen.
- **Case 2:** Mini-Testfälle mit bekannten Fallen (Duplikat, Widerspruch, Prompt-Injection im Text, personenbezogene Daten), um die Checks zu testen. Die Originaldaten des Partners haben eigene Fallen – nicht verändern.
- **Case 1:** Die Bundles kommen vom Partner. Eigene Daten nur für Tests des Zugriffsschutzes (z. B. Nutzer mit/ohne Berechtigung).

## Typische Datenarten (je nach Case)
- **Tabellen:** Aufträge, Bestellungen, Lagerbestände, Maschinendaten/Sensorwerte, Kundenkontakte → CSV/Excel mit `pandas`
- **Dokumente:** Rechnungen, Verträge, Wartungsprotokolle, Angebote, Richtlinien → PDF/Word (`python-docx`, PDF per HTML/Markdown oder `reportlab`, falls installiert)
- **Texte:** E-Mails, Support-Tickets, Kundenbewertungen, Chatverläufe → JSON oder CSV mit Spalten wie Datum, Absender, Betreff, Text
- **Zeitreihen:** realistisch mit Trend, Saisonalität und Rauschen, nicht rein zufällig

## Mengen
- So viel wie nötig, damit es echt wirkt, so wenig, dass die Demo schnell bleibt: meist 50–500 Zeilen bzw. 5–20 Dokumente.

## Ausgabe
1. Skript + erzeugte Dateien
2. Kurze Liste: welche Datei, wie viele Zeilen, welche „Demo-Highlights“ drinstecken
