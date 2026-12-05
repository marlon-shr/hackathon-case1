# Zugriffsregel (eine Seite)

Gilt für alle 3C-Mitarbeitenden und für jeden Agenten, der in ihrem Namen arbeitet. Technische Quelle ist [`solution/policy.yaml`](../../policy.yaml). Eine neue Persona oder eine geänderte Regel ist eine **Datenänderung** und gilt beim nächsten Werkzeugaufruf, ohne Neustart.

## Wer sieht was

| Bundle ↓ · Persona → | eigenes Account-Team (z. B. Delphine → Ferrostahl) | anderes Account-Team (z. B. Teodoro → Ferrostahl) | ohne Account-Team (neue Person, Portfolio-Lead Claudia) |
|---|---|---|---|
| **Portfolio** (alle 7) | public · internal · confidential | public · internal · confidential | public · internal · confidential |
| **Account**, Fach- und Systemwissen | public · internal · confidential | public · internal | public |
| **Account**, Personen und Kontakte (`people/`, Stakeholder, Kontakte, Account-Team) | alles | **nichts** | **nichts** (nur public, davon gibt es hier keine) |
| **Account**, confidential (Risiken, Interviews, Entscheidungen, Konditionen …) | ja | **nie** | **nie** |

Standard ist **verweigern**: unbekannte Persona, fehlende oder unbekannte `sensitivity` (→ wie confidential behandelt), keine passende Regel → kein Zugriff.

## Begründungen (über die Vorgaben hinaus)

1. **Anderes Account-Team sieht public und internal.** Prozesse, Systeme, Glossar und Anforderungen eines anderen Kunden sind wertvoll für Methodik und Vergleiche („Wie haben wir eine HANA-Migration bei einem Kunden mit PI/PO aufgesetzt?“). Die Vorgabe der Aufgabe erlaubt „high-level, non-confidential data“. Confidential bleibt immer gesperrt (Konkurrenzschutz).
2. **Personen- und Kontaktdaten nur für das eigene Account-Team**, auch wenn sie nur `internal` sind. Grund ist die Zweckbindung (DSGVO Art. 5 Abs. 1 b): Die Daten wurden für die Betreuung genau dieses Kunden erhoben, nicht für das Team eines Wettbewerbers.
3. **Keine Spuren gesperrter Inhalte.** Viele freigegebene Konzepte verweisen auf vertrauliche Interviews, und deren Titel, Pfade und Fußnoten enthalten Namen. Die Werkzeugschicht schwärzt deshalb Link-Texte, `sources`, Fußnoten und Titel gesperrter Konzepte (`[nicht freigegeben]`). Eine Suche, die nur im geschwärzten Teil trifft, liefert keinen Treffer.
4. **Ohne Account-Team nur public.** Neue Mitarbeitende und Portfolio-Teams brauchen Kundendetails erst, wenn sie an einem Angebot mitarbeiten. Dann werden sie dem Account-Team zugeordnet (eine Zeile in `policy.yaml`).
5. **„Nicht gefunden“ statt „gesperrt“.** Gesperrte Konzepte werden in Suche, Listen, Links und beim Öffnen so behandelt, als gäbe es sie nicht. So verrät auch die Antwort nicht, dass es etwas gibt.

## Durchsetzung (hält auch bei Prompt Injection)

- **Die Persona kommt nie vom Agenten.** Die Oberfläche schreibt sie in `session.json`, kein Werkzeug hat einen Persona-Parameter. Ein Wechsel der Persona startet eine neue Sitzung.
- **Jede Persona hat ihren eigenen Suchindex** (`kb/persona_index.py`): nur sichtbare Konzepte, nur geschwärzt. Gesperrter Text beeinflusst deshalb weder Treffer noch Rangfolge noch Anzahl. Vorher konnte etwa „<Name> run“ Konzepte nach oben schieben, die im geschwärzten Teil auf die Person verweisen. Der Index wird neu gebaut, sobald sich Policy oder Registry ändern (< 0,1 s).
- **Der Filter sitzt in der Werkzeugschicht** (`kb/tools.py` → `kb/access.py`, `kb/redact.py`), vor Suche, Trefferliste, Titeln, Links und Öffnen. Konzepte werden per ID aus einem Index geholt, Dateipfade wie `../../` funktionieren nicht.
- **OpenCode darf die Daten nicht am Werkzeug vorbei lesen.** In `opencode.json` ist Lesen von Dateien gesperrt (einzige Ausnahme: die Vorlage des eigenen Skills), ebenso Schreiben, Shell, Glob, Grep, List und Webzugriff. Die Ausschreibung liest der Agent nur über `read_input`, Ergebnisse speichert er nur über `save_result`. Den Ordner bestimmt die Plattform aus der Sitzung, nie der Agent.
- **Zugriffsprotokoll je Sitzung:** jede Suche und jedes Öffnen mit Entscheidung und Grund. Export als JSON im Katalog. Gesperrte Konzepte erscheinen dort nur mit Bundle (`account/ferrostahl:…`), weil auch ein Pfad Namen verraten kann.
