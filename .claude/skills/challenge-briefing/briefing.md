# Briefing – START Stuttgart AI Hackathon × Capgemini (Sa 5.12.2026)

Quelle der Vorab-Infos: Guidebook (start-stuttgart.notion.site), Stand 4.12. Vor Ort Abweichungen mit `~~alt~~ neu` markieren.

## Team
- **Teamname:** wird vor Ort festgelegt
- **Marlon:** Wirtschaftsinformatik (Hohenheim) · Stärken: Fullstack (Python/Streamlit, LLM-Anbindung, Oberfläche), Business-Sicht
- **Jona:** Wirtschaftsinformatik (Hohenheim) · Stärken: Fullstack (Python/Streamlit, LLM-Anbindung, Oberfläche), Business-Sicht
- **Rollen am Tag:** Beide Fullstack. Aufteilung nach **Features** statt nach Schichten: jeder baut seine Features komplett (Logik + UI) auf eigenem Branch. Pitch, Business Case und Demo-Daten werden nach dem Plan aus `/ideen-bewertung` verteilt.

## Zeitplan (hart)
| Zeit | Was |
|---|---|
| 10:00 | Check-in, Capgemini, Fasanenweg 9, Leinfelden-Echterdingen, 5. OG |
| 10:45 | Opening & Vorstellung der 3 Cases |
| 11:15 | Team-Anmeldung (2–4 Personen) inkl. Case per Formular |
| 11:35 | **Hacking-Start**, Credits/Keys vom Orga-Team |
| 13:00 | **Office Hours** mit den Case-Partnern – Fragen vorher sammeln |
| 13:30 | Case-Partner gehen (kommen 21:00 zum Finale zurück) |
| 14:30 | Essen |
| **20:00** | **Abgabe-Deadline** – danach keine Änderungen mehr |
| 20:10 | Pitches parallel je Case-Raum, **6 Min. gesamt inkl. Demo** |
| 21:00 | Finale: 3 Case-Sieger pitchen nochmal (6 Min.) |
| 21:30 | Preisverleihung |

## Regeln (Code of Conduct)
- **Alles wird heute vor Ort gebaut.** KI-Tools sind ausdrücklich erlaubt.
- Ein Case pro Team. Deadline 20:00 gilt für alle.
- **Externe Quellen, Modelle, Assets und bestehender Code klar benennen.**
- Nur freigegebene Daten/Systeme/Accounts nutzen. Lizenzen und Vertraulichkeit respektieren.
- Keine Zugangsdaten in Git, Folien oder öffentlichen Chats.

## Abgabe
Formular mit Teamname, Mitgliedern, Case, Prototyp oder Präsentation und **Link zum Code (für die Jury erreichbar)**.
Vorher prüfen: Problem & Zielnutzer klar · Kern-Workflow vorführbar · externe Daten/Modelle/Assets benannt · Demo-Backup vorhanden.

## Pitch
6 Minuten gesamt, Live-Demo oder Präsentation (wir entscheiden). Empfohlene Struktur:
Problem → Lösung (was, für wen) → Demo (wichtigster Workflow) → Impact → Technologie (Tools, Modelle, Daten) → Nächste Schritte.

## Tools & Credits (ab 11:35 vom Orga-Team)
- **OpenRouter** – ein Key (`sk-or-…`) für hunderte Modelle, OpenAI-kompatibel: Base-URL `https://openrouter.ai/api/v1`, Modell als `anbieter/modell`
- **Lovable** – Apps/Websites per Chat (Vibecoding)
- **ElevenLabs** – Sprache: Text-to-Speech, Speech-to-Text, Voice Agents
- **OpenCode** – Coding-Agent/Harness, wird für Case 1 und 3 bereitgestellt
- Verfügbare Modelle/Limits vor Ort: —

---

## Die 3 Cases

### Case 1 · Proposal Intelligence (Capgemini · Kai Blankenhorn)
- **Problem:** Die fiktive Firma Cumulus Cloud Consulting (3C) muss für Ausschreibungen verstreutes Firmenwissen zu einem Angebot bündeln. Jedes Team liefert Wissen als „Knowledge Bundles“ – bisher isolierte Inseln.
- **Aufgabe:** Plattform, auf der Bundles registriert werden; Nutzer wählen Bundles aus und verbinden sie mit ihrem Agenten. **Bundles gegen unbefugten Zugriff schützen.** Am Ende werden Bundles zu Skills kombiniert und ein Angebot erstellt, das die passenden Portfolio-Elemente zu einem attraktiven Angebot verbindet.
- **Daten:** Knowledge Bundles als Google OKF für 2 Kunden und 7 Portfolio-Bereiche, eine Ausschreibung eines Kunden, LLM-Zugang
- **Tools:** OpenCode als Harness, optional Obsidian (als Editor / Viewer / Chat); freie Wahl OSS vs. (Vibe-)Coding; Stack frei
- **Originaltext (Folie vom Partner, deutsch):** [`case-1-original.md`](case-1-original.md) · ausführliche Aufgabe (5 Tasks, Abgabe, RfP): [`challenge/README.md`](../../../challenge/README.md), [`challenge/ferrostahl-rfp.md`](../../../challenge/ferrostahl-rfp.md)
- **Kriterien:** 30 % Angebot (mutig, nutzt Portfolio gut) · 30 % Plattform (wie werden Bundles angeboten, wie einfach nutzbar?) · 10 % Zugriff (Sichtbarkeit kontrolliert & durchgesetzt) · 10 % Skills (Kombination im Chat) · 10 % Pitch
- **Jury:** Kai Blankenhorn (Grip Innovation Lab Lead), Stefan Fütterling (Client Chief Architect), beide Capgemini

### Case 2 · Agents Need a Harness (Mercedes-Benz Vans · Jörg Kramarczyk)
- **Problem:** Nicht das Modell bremst KI-Agenten, sondern dass man nicht sieht/steuert, was sie tun: falsches Problem gelöst, Wissen geht zwischen Sessions verloren, plausible aber falsche Ergebnisse, unbemerkte Risiken (personenbezogene Daten, Prompt-Injections, verbotene Zusagen), wachsende Kosten.
- **Aufgabe:** Dünne, **use-case-unabhängige** Betriebsschicht („Harness“) zwischen Agent und Business-Use-Case, die Arbeit zuverlässig, transparent und steuerbar macht. Kern bleibt gleich, nur die Use-Case-Konfiguration ändert sich.
- **Use Cases:** A · Sales-KPIs (Pflicht): 10 Business-Fragen aus verknüpften Tabellen mit widersprüchlichen KPI-Definitionen · B · Werkstattberichte (Pflicht): ca. 185 Berichte gegen Mängelkatalog und Garantierichtlinie klassifizieren · C · Kunden-E-Mails (Bonus): aus 29 Fallnotizen nach Kommunikationsrichtlinien
- **Daten:** vollständig synthetisch, **mit absichtlichen Fallen** (Widersprüche, Duplikate, fehlende Werte, Prompt-Injections, sensible Infos) – erkennen und transparent behandeln ist Teil der Aufgabe.
- **MVP:** Regeln (immer/nie) · Missions-Vorlage (Ziel, Scope, Abnahmekriterien, offene Fragen) · Wissen (Definitionen, Entscheidungen, Learnings) · Checks (Prüfung, Mehrdeutigkeit & Risiken erkennen/eskalieren) · Übergabe (Ergebnis, Belege, offene Punkte, was verifiziert ist und was nicht). A und B auf demselben Kern.
- **Out of scope:** kein Frontend, kein Modelltraining, keine neue Plattform – Dateien plus ein, zwei Skripte reichen.
- **Kriterien:** 30 % Use-case-unabhängig (viel gemeinsamer Kern, wenig Konfiguration) · 30 % Zuverlässigkeit (korrekt, Fallen erkannt statt versteckt) · 20 % Transparenz (Mensch sieht, was, warum, was offen ist) · 20 % Einfachheit (anderes Team könnte es morgen für neuen Use Case nutzen)
- **Jury:** Jörg Kramarczyk (Product Owner), Michael Oppermann (Lead Architecture Production IT), beide Mercedes-Benz

### Case 3 · Agentic AutoML (Capgemini · Marc Pfitzenmaier)
- **Problem:** Tabellarische Klassifikation in großem Umfang ist mit klassischem ML günstiger, schneller und kontrollierbarer als mit LLMs – aber vom Datenbank-Table zum deploybaren Modell braucht es heute Data-Science-Expertise und manuelle Arbeit.
- **Aufgabe:** **Multi-Agenten-Workflow**, der aus einem beliebigen Tabellendatensatz einen validierten, **lokal deploybaren Klassifikator** macht: Daten profilieren, Modelle wählen und tunen, evaluieren, sauberes getestetes Python-Projekt erzeugen. Modellqualität maximieren, menschliches Eingreifen, Laufzeit und Token-Kosten minimieren, **wiederverwendbar bei neuen Daten**.
- **Daten:** kuratierter Tabellendatensatz für Training und Test
- **Tools:** beliebiger KI-Harness (OpenCode bereitgestellt), öffentliche AI-Skills, Python, freie ML-Bibliotheken (z. B. scikit-learn, Optuna, MLflow)
- **Kriterien:** 30 % Output & Modellqualität (z. B. Macro-F1, Balanced Accuracy, False-Positive-Rate) · 25 % Wiederverwendbarkeit & Autonomie (neue Daten, wenig menschliche Aufsicht) · 20 % Zuverlässigkeit & Laufzeit · 15 % Kosteneffizienz (Tokens, Rechenzeit) · 10 % Pitch
- **Jury:** Marc Pfitzenmaier (Tech Lead), Samet Koyuncu (Delivery Architect), beide Capgemini

---

## Unser Case (nach 10:45 ausfüllen)
- **Gewählter Case:** Case 1 · Proposal Intelligence (Plan: `docs/plan.md`, Überblick: `docs/ueberblick.md`)
- **Warum dieser Case:** —
- **Notizen aus der Vorstellung (wörtlich, was die Partner betonen):**
  - —
- **Bereitgestellte Daten (Dateien, Umfang, Auffälligkeiten):** —
- **Was wäre für den Partner ein Erfolg?** —

## Offene Fragen an die Partner (bis 13:00 sammeln!)
Case 1 (Details in `docs/ueberblick.md`):
- ~~Darf AluTech die internal-Inhalte von Ferrostahl sehen?~~ Entschieden: Konkurrenz = public + internal ohne Personen- und Kontaktdaten, nie confidential (siehe `docs/plan.md`). Nur noch bestätigen lassen.
- Was dürfen Claudia Mertens (SAP-Portfolio) und die neue Person aus den Account-Bundles sehen?
- ~~Muss es OpenCode sein?~~ Entschieden: Wir nutzen OpenCode (Key vorhanden) mit unserem MCP-Server.
- Darf der Agent sagen „dazu gibt es vertrauliche Inhalte“, oder muss er verschweigen, dass es sie gibt?
- Sollen Preise in der Präsentation konkrete Euro-Beträge enthalten, oder genügen Modell und Spanne?
- Wie laufen die Live-Proben ab: auf unserem Rechner, mit Persona-Wechsel in der Oberfläche?
- Welches OpenCode-Setup und welche Modelle werden gestellt, gibt es Limits?
- Präsentation 5 Min. (Aufgabe) oder 6 Min. (Event), Demo inklusive?
- Kommt der neue Fall in der Demo als Freitext oder als vollständige Ausschreibung, und in welchem Dateiformat?

## Notizen
- —
