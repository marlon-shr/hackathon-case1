# T2 · Bundle wählen und mit dem Agenten verbinden

Erzeugt am 05.12.2026 14:52 mit `evidence/make_evidence.py`. Der Ablauf nutzt **dieselben Werkzeuge**, die OpenCode über MCP aufruft (`kb/tools.py`).

## So verbindet ein Vertriebler ein Bundle

1. Oberfläche öffnen (`streamlit run solution/app.py`) und als Persona anmelden.
2. Thema eintippen, auch auf Deutsch. Die Plattform schlägt passende Bundles vor.
3. **„Alle Vorschläge verbinden“** klicken oder einzelne Bundles per Schalter verbinden. Das ist alles.
4. Fragen: im Reiter **„Fragen“** direkt in der Oberfläche (Antwort mit Quellen, Quelle per Klick öffnen) oder in OpenCode. Im Reiter **„Angebot“** startet der Agent das Angebot A–D.
   Der Agent nutzt **ab dem nächsten Werkzeugaufruf** nur die verbundenen Bundles.

Es braucht kein CLI, keine Config und keinen Neustart: Die Oberfläche schreibt die Auswahl in `session.json`, und jedes Werkzeug liest sie bei jedem Aufruf neu.
Alternativ geht es auch per Zuruf im Chat, z. B. „Verbinde das SAP-Portfolio“. Dann ruft der Agent `connect_bundle` auf.
**„Was darf ich sehen?“** (Kopfzeile) zeigt je Bundle, wie viel die Persona sieht und warum der Rest gesperrt ist.
Solange eine Chat-Antwort läuft, ist der Persona-Wechsel gesperrt, damit eine Antwort nie mit fremden Rechten weiterläuft.

## 1 · Katalog: was die Persona zur Auswahl sieht

Persona: **Delphine Achterberg**, Bid Managerin Ferrostahl.

| Bundle | Team | Konzepte | Stand | für Delphine sichtbar |
|---|---|---|---|---|
| `account/alutech` | Account-Team Alutech | 78 | 2026-11-17 | 35 |
| `account/ferrostahl` | Account-Team Ferrostahl | 300 | 2026-11-17 | 300 |
| `portfolio/ai` | 3C.AI Portfolio Team | 35 | 2026-11-17 | 35 |
| `portfolio/cloud` | 3C.Cloud Portfolio Team | 33 | 2026-11-17 | 33 |
| `portfolio/commercial-models` | 3C.Commercial Portfolio Team | 34 | 2026-11-17 | 34 |
| `portfolio/operations` | 3C.Operations Portfolio Team | 37 | 2026-11-17 | 37 |
| `portfolio/robotics` | 3C.Robotics Portfolio Team | 22 | 2026-11-17 | 22 |
| `portfolio/sap` | 3C.SAP Portfolio Team | 22 | 2026-11-17 | 22 |
| `portfolio/web` | 3C.Web Portfolio Team | 31 | 2026-11-17 | 31 |

## 2 · Thema aus der RfP eingeben → Vorschläge

Eingabe: *„SAP HANA migration with fixed price and 24/7 operations afterwards“*

| Vorschlag | passende Inhalte | Beispiele |
|---|---|---|
| `portfolio/commercial-models` | 23 | 3C.FixedScope – Fixed Price & Milestone Contracts · Reference: Fixed-price workload migration waves for a bank · 3C.FixedScope – Typical Use Cases |
| `account/ferrostahl` | 146 | SAP HANA Migration · Ferrostahl Account Risks · Ferrostahl Commercial Terms |
| `portfolio/operations` | 37 | 3C.Operations Portfolio Overview · Reference: 24/7 managed detection for a European bank · Reference: Platform team as a service for an energy company |
| `portfolio/sap` | 22 | 3C.InsightGrid – SAP Business Data Cloud · 3C.RISEPath – S/4HANA & RISE Transformation · 3C.RISEPath – Typical Use Cases |
| `portfolio/web` | 16 | Reference: Headless commerce for a European retailer · 3C.Composable – Composable Commerce & DXP · Reference: Global DXP replatforming for an automotive manufacturer |

## 3 · Die Auswahl begrenzt den Agenten wirklich

Dreimal dieselbe Agenten-Anfrage `search("service levels 24/7 operations")`, dazwischen ändert sich nur die Auswahl:

### Nur `portfolio/sap` verbunden

```
Treffer für „service levels 24/7 operations“ (durchsucht: portfolio/sap):

1. **3C.GreenLedger – Carbon Accounting in SAP** `portfolio/sap:items/green-ledger` · Portfolio Item · internal
   Booking-level and product-level carbon accounting in SAP Green Ledger and Sustainability Footprint Management, turning emissions into a financial dimension.
   # Summary 3C.GreenLedger puts carbon on the books. It embeds booking-level and product-level emissions into SAP Green Ledger and Sustainability Footprint Management, making carbon a first-class financial dimension. Part of the [3C.SAP portfolio](../overview/portfolio-overview.md)
2. **Reference: Product carbon footprints for a medical technology leader** `portfolio/sap:references/green-ledger-medtech-product-footprint` · Reference · internal
   3C set up product-level carbon footprints in SAP Sustainability Footprint Management for one major product line of a global medical technology leader.
   # Client Context Global medical technology leader with a worldwide sustainability programme; the engagement covers one product line in a single plant network of the group. # Challenge - Product carbon data unavailable for sustainability steering - Supplier emission data inconsist
3. **3C.AutonomousERP – Autonomous SAP Processes** `portfolio/sap:items/autonomous-erp` · Portfolio Item · internal
   End-to-end autonomous finance and order-to-cash processes built on SAP Joule agents and Joule Studio custom agents, with humans handling exceptions under full audit trail.
   … Pilot agents rarely meet production control requirements. # Scope of Services - Autonomy design per process: decision rights, approval thresholds and exception paths agreed with finance and audit. - Configuration of SAP Joule assistants and agents for finance and order-to-cash sc
4. **3C.InsightGrid – SAP Business Data Cloud** `portfolio/sap:items/insight-grid` · Portfolio Item · internal
   Production-grade data foundations on SAP Business Data Cloud, with Datasphere, SAP data products, a business knowledge graph and zero-copy sharing to analytics platforms.
   … initiatives stall because SAP data is not ready for use. # Scope of Services - Assessment of the SAP data estate with a roadmap from SAP BW and BW/4HANA to SAP Business Data Cloud. - Datasphere design: spaces, models, semantic layer, access control and data product governance. -
```

Zitierte Bundles: `portfolio/sap` (verbunden: `portfolio/sap`)

### `portfolio/operations` dazu verbunden

```
Treffer für „service levels 24/7 operations“ (durchsucht: portfolio/operations, portfolio/sap):

1. **3C.ManagedCloud – Service Levels** `portfolio/operations:items/managed-cloud-service-levels` · Service Level Specification · internal
   Priority-based response and restore times, service hours and availability target of 3C.ManagedCloud.
   Service levels of [3C.ManagedCloud](managed-cloud.md). # Service Levels | Priority | Response | Restore | |---|---|---| | P1 | 15 min | 4 h | | P2 | 30 min | 8 h | | P3 | 4 h | 3 business days | - Service hours: 24/7/365 - Availability target: 99.95% per month # Priority Definiti
2. **3C.ShieldOps – Service Levels** `portfolio/operations:items/shield-ops-service-levels` · Service Level Specification · internal
   Priority-based response and restore times, service hours and availability target of 3C.ShieldOps.
   Service levels of [3C.ShieldOps](shield-ops.md). # Service Levels | Priority | Response | Restore | |---|---|---| | P1 | 10 min | 1 h to containment | | P2 | 30 min | 4 h | | P3 | 4 h | 2 business days | - Service hours: 24/7/365 - Availability target: 99.95% per month for the de
3. **3C.AppRun – Service Levels** `portfolio/operations:items/app-run-service-levels` · Service Level Specification · internal
   Priority-based response and restore times, service hours and availability target of 3C.AppRun.
   Service levels of [3C.AppRun](app-run.md). # Service Levels | Priority | Response | Restore | |---|---|---| | P1 | 15 min | 4 h | | P2 | 1 h | 8 h | | P3 | 4 h | 5 business days | - Service hours: 24/7 for P1; local business hours with follow-the-sun cover for P2 and P3 - Availab
4. **3C.AgentOps – Service Levels** `portfolio/operations:items/agent-ops-service-levels` · Service Level Specification · internal
   Priority-based response and restore times, service hours and availability target of 3C.AgentOps.
   Service levels of [3C.AgentOps](agent-ops.md). # Service Levels | Priority | Response | Restore | |---|---|---| | P1 | 15 min | 4 h | | P2 | 1 h | 1 business day | | P3 | 1 business day | 5 business days | - Service hours: 24/7 for P1 agents; follow-the-sun business hours for P2
```

Zitierte Bundles: `portfolio/operations` (verbunden: `portfolio/sap`, `portfolio/operations`)

### `portfolio/sap` wieder getrennt

```
Treffer für „service levels 24/7 operations“ (durchsucht: portfolio/operations):

1. **3C.ManagedCloud – Service Levels** `portfolio/operations:items/managed-cloud-service-levels` · Service Level Specification · internal
   Priority-based response and restore times, service hours and availability target of 3C.ManagedCloud.
   Service levels of [3C.ManagedCloud](managed-cloud.md). # Service Levels | Priority | Response | Restore | |---|---|---| | P1 | 15 min | 4 h | | P2 | 30 min | 8 h | | P3 | 4 h | 3 business days | - Service hours: 24/7/365 - Availability target: 99.95% per month # Priority Definiti
2. **3C.ShieldOps – Service Levels** `portfolio/operations:items/shield-ops-service-levels` · Service Level Specification · internal
   Priority-based response and restore times, service hours and availability target of 3C.ShieldOps.
   Service levels of [3C.ShieldOps](shield-ops.md). # Service Levels | Priority | Response | Restore | |---|---|---| | P1 | 10 min | 1 h to containment | | P2 | 30 min | 4 h | | P3 | 4 h | 2 business days | - Service hours: 24/7/365 - Availability target: 99.95% per month for the de
3. **3C.AppRun – Service Levels** `portfolio/operations:items/app-run-service-levels` · Service Level Specification · internal
   Priority-based response and restore times, service hours and availability target of 3C.AppRun.
   Service levels of [3C.AppRun](app-run.md). # Service Levels | Priority | Response | Restore | |---|---|---| | P1 | 15 min | 4 h | | P2 | 1 h | 8 h | | P3 | 4 h | 5 business days | - Service hours: 24/7 for P1; local business hours with follow-the-sun cover for P2 and P3 - Availab
4. **3C.AgentOps – Service Levels** `portfolio/operations:items/agent-ops-service-levels` · Service Level Specification · internal
   Priority-based response and restore times, service hours and availability target of 3C.AgentOps.
   Service levels of [3C.AgentOps](agent-ops.md). # Service Levels | Priority | Response | Restore | |---|---|---| | P1 | 15 min | 4 h | | P2 | 1 h | 1 business day | | P3 | 1 business day | 5 business days | - Service hours: 24/7 for P1 agents; follow-the-sun business hours for P2
```

Zitierte Bundles: `portfolio/operations` (verbunden: `portfolio/operations`)

### Zugriff auf ein nicht verbundenes Bundle

```
search(bundle="portfolio/sap") → Bundle `portfolio/sap` ist nicht verbunden. Verbunden: portfolio/operations
```
```
open_concept("portfolio/sap:items/rise-path") → Nicht gefunden oder kein Zugriff (Policy).
```

## 4 · Access-Log dieser Sitzung

13 Einträge. Genutzte Bundles laut Log: `portfolio/operations`, `portfolio/sap`. Der Zugriff auf das getrennte Bundle ist als verweigert protokolliert:

```
14:52:48  open   portfolio/sap:items/rise-path            nicht gefunden / nicht verbunden
```

## Nicht beigelegt
Screenshots der Oberfläche und ein eigener OpenCode-Mitschnitt für T2 liegen nicht bei. Den Ablauf (Thema suchen, Bundle verbinden, fragen, Bundle trennen) zeigen wir live in der Demo. Dass die Auswahl den Agenten begrenzt, belegen die Aufrufe oben: Es sind dieselben Werkzeuge, die OpenCode über MCP nutzt. Echte OpenCode-Läufe mit verbundenen Bundles stehen in [T3](../T3/README.md) und [T5](../T5/README.md).
