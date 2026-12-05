# T1 · Plattform zum Registrieren von Bundles

Erzeugt am 05.12.2026 14:52 mit `evidence/make_evidence.py` (echte Läufe).

## Architektur und Prinzipien

```
registry.yaml ──▶ Index (SQLite FTS5, im Speicher) ──▶ Suchindex je Persona ──▶ Werkzeuge (kb/tools.py) ──MCP──▶ OpenCode / Chat
                                                       (nur Sichtbares, geschwärzt)          │
                                                        policy.yaml + session.json ──────────┘  (Prüfung bei jedem Aufruf)
```

- **Bundle hinzufügen ist eine Datenänderung:** ein Eintrag in `registry.yaml`, per CLI oder von Hand. Kein Code wird geändert.
- **Ein Konzept = eine Datei**, ID = Pfad ohne `.md`. `index.md` und `log.md` sind reserviert und keine Konzepte.
- **Der Agent bekommt Werkzeuge, keine Dateien.** Suchen, Öffnen und Links laufen nur über `kb/tools.py`, und dort sitzt die Zugriffsprüfung.
- **Jede Persona sucht in ihrem eigenen Index** (`kb/persona_index.py`): nur Konzepte, die sie sehen darf, in geschwärzter Fassung. Warum, steht in [T4](../T4/README.md).
- **Deutsche Anfragen** werden über ein Glossar (`synonyme.yaml`) um englische Fachbegriffe ergänzt. Das Glossar ist eine Datei, Ergänzen braucht keinen Code.
- **Ändert sich `registry.yaml`, `policy.yaml` oder `synonyme.yaml`, gilt das beim nächsten Aufruf.** Ein Neustart ist nicht nötig.

## Bundle hinzufügen

```
$ python -m kb.cli add portfolio/robotics ../bundles/portfolio/robotics
Registriert: portfolio/robotics -> bundles/portfolio/robotics (22 Konzepte, Stand 2026-11-17)
```

Vorher 8 Bundles, danach 9. Registrieren und Neuindizieren hat 353 ms gedauert. Beschreibung, Team und Stand werden aus dem Bundle selbst gelesen und lassen sich per `--team` und `--description` überschreiben.

## Alle registrierten Bundles

| Bundle | Team | Konzepte | reservierte Dateien (nicht gezählt) | Stand |
|---|---|---|---|---|
| `account/alutech` | Account-Team Alutech | 78 | 17 | 2026-11-17 |
| `account/ferrostahl` | Account-Team Ferrostahl | 300 | 17 | 2026-11-17 |
| `portfolio/ai` | 3C.AI Portfolio Team | 35 | 6 | 2026-11-17 |
| `portfolio/cloud` | 3C.Cloud Portfolio Team | 33 | 6 | 2026-11-17 |
| `portfolio/commercial-models` | 3C.Commercial Portfolio Team | 34 | 5 | 2026-11-17 |
| `portfolio/operations` | 3C.Operations Portfolio Team | 37 | 5 | 2026-11-17 |
| `portfolio/robotics` | 3C.Robotics Portfolio Team | 22 | 5 | 2026-11-17 |
| `portfolio/sap` | 3C.SAP Portfolio Team | 22 | 5 | 2026-11-17 |
| `portfolio/web` | 3C.Web Portfolio Team | 31 | 5 | 2026-11-17 |
| **9 Bundles** | | **592** | | |

## Volltextsuche: Qualität und Tempo

Gesucht wird über Titel, Beschreibung, Tags und den **ganzen Text** der Konzepte. Das Ranking nutzt BM25: Der Titel zählt mehr, Phrasen in Anführungszeichen werden exakt gesucht. Gemessen wurde auf allen 9 Bundles.

| Anfrage | Art | erwartetes Konzept | Rang | Zeit | |
|---|---|---|---|---|---|
| `CDS views` | Begriff | `account/ferrostahl:systems/cds-views` | 2 | 6.7 ms | bestanden |
| `fallback Oracle` | zwei Wörter | `account/ferrostahl:systems/oracle-database` | 3 | 0.6 ms | bestanden |
| `RISEPath owner` | Faktenfrage | `portfolio/sap:items/rise-path` | 2 | 0.7 ms | bestanden |
| `"maintenance deadline"` | Phrase | `portfolio/sap:items/rise-path-use-cases` | 1 | 0.1 ms | bestanden |
| `24/7 operations SLA` | mehrere Wörter | `portfolio/operations:items/managed-cloud-service-levels` | 1 | 1.1 ms | bestanden |
| `outcome-based pricing` | Fachbegriff | `portfolio/commercial-models:items/outcome-share` | 3 | 1.0 ms | bestanden |
| `custom code reduction BTP` | mehrere Wörter | `portfolio/sap:items/clean-core` | 1 | 1.2 ms | bestanden |


**7 von 7** erwarteten Konzepten unter den Top 3.

## Deutsche Anfragen (Glossar Deutsch → Englisch)

Die Bundles sind englisch, Vertrieb und Ausschreibungen oft deutsch. `synonyme.yaml` ergänzt jede Anfrage um englische Fachbegriffe (rund 130 Einträge, längere Wörter treffen auch als Wortteil). „ohne Glossar“ ist dieselbe Suche nur mit den eingetippten Wörtern.

| Anfrage | ergänzt um | Treffer ohne Glossar | erwartetes Konzept | Rang mit Glossar | |
|---|---|---|---|---|---|
| `Rechenzentrum verlassen` | "data center" datacenter exit | 0 | `portfolio/commercial-models:references/self-fund-travel-data-center-exit` | 1 | bestanden |
| `Festpreis Risikozuschlag` | "fixed price" "fixed scope" price pricing risk | 0 | `portfolio/commercial-models:items/fixed-scope` | 2 | bestanden |
| `Dienstgüte Verfügbarkeit Bereitschaft` | "on-call" "24/7" availability sla | 0 | `portfolio/operations:items/managed-cloud-service-levels` | 1 | bestanden |
| `erfolgsabhängige Vergütung` | "outcome-based" "gain share" | 0 | `portfolio/commercial-models:items/outcome-share` | 2 | bestanden |
| `Schnittstellen EDI Lieferanten` | interface integration api | 35 | `account/ferrostahl:systems/edi-connection` | 3 | bestanden |


**5 von 5** unter den Top 3. Grenze: `Altdokumentation Bestandsaufnahme` steht nicht im Glossar und liefert 0 Treffer. Das ist Stichwortsuche, keine Bedeutungssuche.

## Konzept per ID öffnen

```
# 3C.RISEPath – S/4HANA & RISE Transformation
Quelle: `portfolio/sap:items/rise-path`

- **type**: Portfolio Item
- **title**: 3C.RISEPath – S/4HANA & RISE Transformation
- **description**: End-to-end ECC-to-S/4HANA transformation with RISE with SAP, delivered through a standardized Bluefield, Brownfield or Greenfield method from assessment to stabilization after go-live.
- **tags**: ['sap', 'rise-path', 's4hana', 'rise-with-sap', 'ecc-transformation']
- **sensitivity**: internal
- **portfolio**: sap
- **brand**: 3C.RISEPath
- **maturity**: 10
- **owner**: Emeka Oyelaran
- **delivery_models**: ['fixed-price', 'time-and-materials']
- **status**: stable
- **verified**: {'by': 'human:eoyelaran', 'at': datetime.datetime(2026, 11, 17, 14, 0, tzinfo=datetime.timezone.utc)}
- **stale_after**: 2027-05-17 09:00:00+00:00
…
```

Die Metadaten kommen vollständig mit. `maturity` (Reifegrad der Leistung) und `status` (Lebenszyklus des Artikels) bleiben getrennte Felder.

## Alter Pfad (Alias) führt zum aktuellen Konzept

**158 von 158** Aliasen führen auf das aktuelle Konzept. `open_concept` nimmt alte und neue IDs gleichermaßen an. Beispiele nennen wir hier bewusst nicht: In den Daten tragen nur vertrauliche Konzepte und Personenkonzepte Aliase, und die alten Pfade enthalten zum Teil die ursprünglichen, nicht neutralisierten Namen.

## Links folgen

```
Links von **3C.RISEPath – S/4HANA & RISE Transformation** `portfolio/sap:items/rise-path`

### Verweist auf
- **3C.SAP Portfolio Overview** `portfolio/sap:overview/portfolio-overview` – Mission, scope, boundaries and items of the 3C.SAP portfolio for transforming and extending SAP landscapes, including SAP platform AI, data and sustainability.
- **3C.RISEPath – Typical Use Cases** `portfolio/sap:items/rise-path-use-cases` – Typical use cases of 3C.RISEPath, covering instance consolidation, brownfield conversion under a maintenance deadline and onboarding of acquired entities to a RISE template.
- **Reference: Global S/4HANA template for an automotive supplier** `portfolio/sap:references/rise-path-automotive-global-template` – 3C consolidated fourteen regional ECC instances of a global automotive supplier into one S/4HANA template on RISE with SAP, delivered in six waves.
- **Reference: ECC consolidation for a consumer goods group** `portfolio/sap:references/rise-path-consumer-goods-ecc-consolidation` – 3C converted and consolidated eight acquired ECC systems of a consumer goods group onto S/4HANA, with the final wave moved to RISE with SAP.
- **Reference: Validated S/4HANA conversion for a pharmaceutical manufacturer** `portfolio/sap:references/rise-path-pharma-validated-conversion` – 3C converted the GxP-regulated ECC landscape of a pharmaceutical manufacturer to S/4HANA with validated test automation and audit-ready evidence.
- **Reference: Wave-based Bluefield transformation for a retail group** `portfolio/sap:references/rise-path-retail-bluefield-waves` – 3C is transforming the finance, merchandising and supply chain ECC systems of a North American retail group to S/4HANA on RISE in five Bluefield waves.

### Wird verlinkt von
- **3C.RISEPath – Typical Use Cases** `portfolio/sap:items/rise-path-use-cases` – Typical use cases of 3C.RISEPath, covering instance consolidation, brownfield conversion under a maintenance deadline and onboarding of acquired entities to a RISE template.
- **3C.SAP Portfolio Overview** `portfolio/sap:overview/portfolio-overview` – Mission, scope, boundaries and items of the 3C.SAP portfolio for transforming and extending SAP landscapes, including SAP platform AI, data and sustainability.
- **3C.SAP Portfolio Team** `portfolio/sap:overview/portfolio-team` – Portfolio lead and offering owners of the 3C.SAP portfolio with their responsibilities.
- **Reference: Global S/4HANA template for an automotive supplier** `portfolio/sap:references/rise-path-automotive-global-template` – 3C consolidated fourteen regional ECC instances of a global automotive supplier into one S/4HANA template on RISE with SAP, delivered in six waves.
- **Reference: ECC consolidation for a consumer goods group** `portfolio/sap:references/rise-path-consumer-goods-ecc-consolidation` – 3C converted and consolidated eight acquired ECC systems of a consumer goods group onto S/4HANA, with the final wave moved to RISE with SAP.
- **Reference: Validated S/4HANA conversion for a pharmaceutical manufacturer** `portfolio/sap:references/rise-path-pharma-validated-conversion` – 3C converted the GxP-regulated ECC landscape of a pharmaceutical manufacturer to S/4HANA with validated test automation and audit-ready evidence.
- **Reference: Wave-based Bluefield transformation for a retail group** `portfolio/sap:references/rise-path-retail-bluefield-waves` – 3C is transforming the finance, merchandising and supply chain ECC systems of a North American retail group to S/4HANA on RISE in five Bluefield waves.
```

Ausgehende Links werden aus den relativen Markdown-Links aufgelöst, Rückverweise aus allen Konzepten des Bundles berechnet.
