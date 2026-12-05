# Ablaufplan Sa 5.12. – Hacking 11:35 bis 20:00 (≈ 8,5 h)

| Zeit | Was | Ergebnis |
|---|---|---|
| 10:00 | Check-in, WLAN prüfen (sonst Hotspot) | Laptops laufen, Claude Code offen |
| 10:45 | Cases anhören → Notizen direkt mit `/challenge-briefing` | Briefing ergänzt |
| bis 11:15 | Case wählen (`/ideen-bewertung`, Schritt 0), **Team + Case anmelden** | Anmeldung raus |
| 11:15–11:35 | Neues Repo aus Vorlage, beide klonen, Partner einladen | Beide arbeiten im selben Repo |
| 11:35 | Keys holen, `.env` + ggf. OpenRouter für Claude Code einrichten | KI-Aufruf funktioniert |
| bis 12:15 | `/ideen-bewertung` → Idee + Plan (`docs/plan.md`) | Beide wissen, was sie bauen |
| bis 12:45 | **Fragen an die Partner** sammeln (Briefing) | Fragenliste |
| 13:00 | **Office Hours** – Partner sind nur bis 13:30 da! | Antworten im Briefing |
| bis 15:30 | Kern bauen (Essen 14:30 kurz) | Kern-Workflow läuft einmal komplett |
| bis 18:30 | Ausbauen, Fallen/Qualität, Messwerte | Demo-reif |
| **18:30** | **Feature-Freeze** – nur noch Fehler beheben | |
| bis 19:15 | `/demo-check`, Demo-Backup aufnehmen, `/business-case` | Backup-Video, Zahlen |
| bis 19:40 | `/pitch-deck`, `/jury-qa`, Pitch 2× laut üben (6 Min.) | Sitzt in der Zeit |
| **bis 19:45** | Repo öffentlich, README „Quellen & Hilfsmittel“, **Abgabe-Formular** | Abgegeben (Deadline 20:00 ist hart) |
| 20:10 | Pitch | |

## Rollen
- **Beide Fullstack, Aufteilung nach Features:** Jeder baut seine Features komplett (KI-Logik + ggf. Oberfläche) auf eigenem Branch (`jona/...`, `marlon/...`).
- **Wer was baut**, legt `/ideen-bewertung` Schritt 2 in `docs/plan.md` fest. Pro Feature gibt es eine verantwortliche Person.
- **Konflikte vermeiden:** Jedes Feature bekommt einen eigenen Tab oder eine eigene Datei. Die Hauptdatei bindet die Features nur ein. Wer die zentrale KI-Datei oder gemeinsame Hilfsdateien ändert, sagt vorher kurz Bescheid.
- **Ab dem Feature-Freeze:** Einer übernimmt `/demo-check` und den Bugfix, der andere `/business-case` und `/pitch-deck`. `/jury-qa` und das Üben machen beide zusammen.
- Beide: alle 60–90 Min. kurz synchronisieren und mergen (`/git-sync`)

## Goldene Regeln
1. Um 15:30 muss der Kern-Workflow einmal von vorne bis hinten laufen.
2. Feature-Freeze 18:30 ist heilig.
3. Abgabe vor 19:45 – nicht auf die letzte Minute.
4. Bewertungskriterien des Cases sind die Checkliste für alles.
