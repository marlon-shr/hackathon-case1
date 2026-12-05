---
name: demo-check
description: Lösung vor Pitch und Abgabe prüfen – Abstürze, Platzhalter, Laufzeit, Keys, Bewertungskriterien des Cases, Quellenangaben und Abgabe-Checkliste – und kritische Fehler direkt beheben. Nutzen nach dem Feature-Freeze (18:30), spätestens 19:15.
---

# Demo- & Abgabe-Check

## 1. Gegen die Bewertungskriterien prüfen
Lies den gewählten Case im Briefing. Gehe **jedes Kriterium mit Gewicht** durch: Was zeigt unsere Lösung dazu konkret, und wo ist es im Pitch/in der Demo sichtbar? Fehlt etwas Sichtbares → 🔴 oder 🟡.

## 2. Technisch prüfen
- Kern-Workflow Schritt für Schritt durchgehen: Absturzstellen (fehlende Dateien, leere Eingaben, API-Fehler, Timeouts, Token-Limit)?
- Platzhalter: „TODO“, Lorem ipsum, Beispielnamen, gemischte Sprachen
- Langsame Schritte → Ergebnisse cachen oder vorberechnen
- Startbefehl aus der README funktioniert auf einem frisch geklonten Stand
- Keine Keys im Code oder in der Git-Historie, `.env` und `.claude/settings.local.json` nicht committet

## 3. Ausgabe
- 🔴 muss behoben werden / 🟡 sollte / 🟢 okay
- 🔴-Punkte direkt beheben, 🟡 nur nach Rückfrage

## 4. Abgabe-Checkliste (Deadline 20:00, Ziel 19:45)
- [ ] Problem und Lösung in **einem Satz** (README oben + Pitch)
- [ ] Kern-Workflow 2× erfolgreich durchgespielt
- [ ] **Demo-Backup** aufgenommen: Windows **Win+Alt+R** (Xbox Game Bar), Mac **Cmd+Shift+5** → `pitch/demo-backup.mp4` (nicht committen, wenn groß)
- [ ] README: „Starten“, „Was die Lösung macht“, **„Quellen & Hilfsmittel“** vollständig (Modelle, Bibliotheken, Daten, KI-Tools, vorbereitete Skills)
- [ ] Repo **öffentlich** bzw. für die Jury erreichbar – Link in einem privaten Browserfenster testen
- [ ] Abgabe-Formular: Teamname, Mitglieder, Case, Prototyp/Präsentation, Code-Link
