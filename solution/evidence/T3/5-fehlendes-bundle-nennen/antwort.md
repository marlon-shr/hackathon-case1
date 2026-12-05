**Frage:** Could we offer humanoid robots for Ferrostahl's warehouse and logistics?

---

### Kurzfassung

**Nein, aktuell auf keinen Fall.** In der laufenden Ausschreibung (RfP FS-IT-2026-117) würde ein solches Angebot das Vergaberisiko massiv erhöhen, da Ferrostahl ausschließlich die Migration und den Betrieb des ERP-Kerns (LogiCore) beschafft (`read_input`). Zudem kämpft die Logistik von Ferrostahl mit elementaren Prozess- und Schnittstellenproblemen (`account/ferrostahl:people/aylin-demir`), und das hierfür zuständige 3C-Robotics-Portfolio ist derzeit nicht angebunden.

---

### Belegt: Was RfP, Kunde und Bundles sagen

1. **Ausschreibungsfokus (RfP FS-IT-2026-117):**
   * Ferrostahl beschafft in den Losen A, B und C ausschließlich die Fertigstellung der Migration von Oracle auf SAP HANA, den anschließenden Betrieb von LogiCore und den Vorbereitungspfad für S/4HANA (`read_input`).
   * Physische Robotik oder Lagerautomatisierung sind weder gefordert noch im Scope (`read_input`). Ferrostahl straft ungedeckte Versprechen und generische Angebote explizit ab (*„promises that are not backed by the bidder’s own capabilities will be scored down“*, `read_input`).

2. **Reale Lage in Ferrostahls Lager und Logistik:**
   * Die Logistik (Auftragsabwicklung, Kommissionierung, Versand) läuft über das Altsystem SAP LogiCore und ist eng an die Automobil-OEM-Belieferung gekoppelt (`account/ferrostahl:people/aylin-demir`).
   * Kritische Liefertermine werden informell per Zuruf und Telefonat mit Lager und Disposition geklärt (`account/ferrostahl:processes/delivery-issue-escalation`).
   * *(Nur intern / vertraulich):* Das größte operative Risiko in der Logistik ist die instabile Schnittstelle zum Sequenzierer SEQ-Master; falsche Reihenfolgen führen heute zu manuellem Nachsortieren am Band (`account/ferrostahl:interviews/2026-07-15-aylin-demir`).

3. **Status der 3C-Fähigkeiten zu humanoiden Robotern:**
   * Der Betrieb von Robotern wird bei 3C über **3C.FactoryRun** abgedeckt (`portfolio/operations:items/factory-run`, Maturity 4/10, Owner Diego Paredes), das u. a. `3C.HumanoidWorks` aus dem Portfolio 3C.Robotics operativ betreuen kann (`portfolio/operations:items/factory-run`).
   * Abrechnungsmodelle für Roboter-Betriebsstunden existieren im Portfolio Commercial (`portfolio/commercial-models:items/pay-per-use`, `portfolio/commercial-models:references/pay-per-use-logistics-robot-hours`).
   * Die eigentlichen Konzeptions-, Integrations- und Pilotleistungen für humanoide Roboter liegen jedoch im Portfolio `portfolio/robotics` („plan, validate, integrate and safeguard AI-driven robots and humanoids“), welches **in dieser Sitzung nicht verbunden ist**.

---

### Unsere Empfehlung

* **Nicht im aktuellen Angebot anbieten:** Ein Vorstoß mit humanoiden Robotern im aktuellen RfP würde 3C als unkonzentriert und unpassend für den dringend benötigten „One Cut-over“-Erfolg positionieren (`read_input`).
* **Fokus auf Kernstabilisierung:** Höchste Priorität hat die termingerechte Fertigstellung der HANA-Migration und der Schutz der Logistik-Schnittstellen (insb. SEQ-Master und OEM-IDocs), um Bandstillstände zu vermeiden (`read_input`, `account/ferrostahl:interviews/2026-07-15-aylin-demir`).
* **Zukunftsthema für Phase nach Cut-over:** Sollte Ferrostahl nach erfolgreichem Go-Live (geplant bis 30.06.2027) im Rahmen von S/4HANA oder Logistikmodernisierungen Automatisierung im Lager evaluieren wollen, kann dies separat platziert werden.

---

### Lücken und fehlende Bundles

* **Nicht verbundenes Bundle:** Um die genauen Leistungen, Reifegrade und Voraussetzungen von 3C für humanoide Roboter (`3C.HumanoidWorks`) fundiert zu prüfen, müsste in der Oberfläche das Bundle `portfolio/robotics` verbunden werden.

---

### Verwendete Quellen

* **account/ferrostahl:**
  * `account/ferrostahl:people/aylin-demir`
  * `account/ferrostahl:processes/delivery-issue-escalation`
  * `account/ferrostahl:interviews/2026-07-15-aylin-demir` *(confidential)*
* **portfolio/operations:**
  * `portfolio/operations:items/factory-run`
* **portfolio/commercial-models:**
  * `portfolio/commercial-models:items/pay-per-use`
  * `portfolio/commercial-models:references/pay-per-use-logistics-robot-hours`
* **Eingabe:**
  * `read_input` (RfP FS-IT-2026-117)

--- stderr ---
[0m
> build · google/gemini-3.8-flash
[0m
[0m→ [0mSkill "bundles-kombinieren"
[0m⚙ [0mbundles_read_input Unknown
[0m⚙ [0mbundles_list_bundles Unknown
[0m⚙ [0mbundles_search {"query":"humanoid"}
[0m⚙ [0mbundles_search {"query":"robot"}
[0m⚙ [0mbundles_open_concept {"concept_id":"portfolio/operations:items/factory-run"}
[0m⚙ [0mbundles_search {"query":"warehouse","bundle":"account/ferrostahl"}
[0m⚙ [0mbundles_search {"query":"logistics","bundle":"account/ferrostahl"}
[0m⚙ [0mbundles_search {"query":"robot","bundle":"account/ferrostahl"}
[0m⚙ [0mbundles_search {"query":"robot","bundle":"portfolio/ai"}
[0m⚙ [0mbundles_search {"query":"warehouse","bundle":"portfolio/sap"}
[0m⚙ [0mbundles_search {"query":"logistics","bundle":"portfolio/sap"}
[0m⚙ [0mbundles_open_concept {"concept_id":"portfolio/commercial-models:references/pay-per-use-logistics-robot-hours"}
[0m⚙ [0mbundles_open_concept {"concept_id":"account/ferrostahl:interviews/2026-07-15-aylin-demir"}
[0m⚙ [0mbundles_open_concept {"concept_id":"portfolio/operations:items/factory-run-use-cases"}
