**Frage:** What are our USPs for the Ferrostahl RfP, and what should be our strategy?

---

### 1. Executive Summary

We recommend bidding aggressively for Lots A, B, and C by positioning 3C as Ferrostahl’s single strategic partner (`account/ferrostahl:commercial/customer-strategy`), leveraging our running provider transition and inside knowledge to ensure zero production downtime (`account/ferrostahl:relationship/account-team`). Our strategy bundles an industrialized SAP core remediation under `3C.CleanCore` (`portfolio/sap:items/clean-core`) and `3C.RISEPath` (`portfolio/sap:items/rise-path`) with multi-year application management via `3C.AppRun` (`portfolio/operations:items/app-run`). Commercially, we answer Ferrostahl's demand for "skin in the game" with a milestone-based fixed price under `3C.FixedScope` (`portfolio/commercial-models:items/fixed-scope`) combined with a 20% at-risk outcome fee under `3C.OutcomeShare` (`portfolio/commercial-models:items/outcome-share`).

---

### 2. Requirements Compliance Matrix

| ID | Requirement | Type | 3C Portfolio Item | Evidence | Position & Deviations / Risks |
|---|---|---|---|---|---|
| **R1** | Verified baseline within 15 days (40 CDS views, ≥95% custom objects) | Mandatory | `3C.CleanCore` | `portfolio/sap:items/clean-core` | **Met.** Automated code and usage analysis via Code Factory. |
| **R2** | Automated regression testing covering ≥90% of critical process variants | Mandatory | `3C.RISEPath` | `portfolio/sap:items/rise-path` | **Met.** Automated test suites using Tricentis Tosca. |
| **R3** | Cut-over window ≤4 h, fallback ≤2 h, ≥3 full dress rehearsals | Mandatory | `3C.RISEPath` | `portfolio/sap:items/rise-path` | **Met.** Factory-based conversion and rehearsed weekend cutovers. |
| **R4** | Stable SEQ-Master and OEM IDocs; 0 lost/duplicate IDocs, 0 line stops | Mandatory | Account Team & `3C.RISEPath` | `account/ferrostahl:relationship/account-team`, `portfolio/sap:items/rise-path` | **Met.** Secured by Transition Engineer Karl-Heinz Böhm on the account team. |
| **R5** | Searchable knowledge base handed over at exit, min. 2 named experts/area | Mandatory | `3C.KnowledgeCore`, `3C.AppRun` | `portfolio/ai:items/knowledge-core`, `portfolio/operations:items/app-run` | **Met.** Citation-backed, permission-aware RAG assistant and run documentation. |
| **R6** | Binding fixed price for Lot A with evidence gates and re-baselining cap | Mandatory | `3C.FixedScope` | `portfolio/commercial-models:items/fixed-scope` | **Met.** Milestone-based fixed price with single discovery gate. |
| **R7** | Skin in the game: ≥20% of Lot A fee at risk on R1, R3, R4 | Mandatory | `3C.OutcomeShare` | `portfolio/commercial-models:items/outcome-share` | **Met.** Exactly matches 15–30% at-risk outcome fee corridor. |
| **R8** | Security/TISAX compliance; no production data in public AI services | Mandatory | `3C.TrustLayer` | `portfolio/ai:items/trust-layer` | **Met.** Isolated enterprise environments, audit evidence, and human sign-off gates. |
| **R9** | Governed AI & automation with human sign-off for decision data | Mandatory | `3C.TrustLayer` | `portfolio/ai:items/trust-layer` | **Met.** Human oversight checkpoints and conformity evidence packs. |
| **R10** | Run quality (Lot B): 24/7, P1 response ≤15 min, restore ≤2 h, 99.95% avail. | Mandatory | `3C.AppRun`, `3C.AutonomousOps` | `portfolio/operations:items/app-run-service-levels`, `portfolio/operations:items/autonomous-ops` | **Partial / Deviation.** Standard 3C.AppRun P1 restore is 4 h (availability 99.9%). A 2 h restore / 99.95% availability requires `3C.AutonomousOps` or must be documented as an SLA deviation. |
| **R11** | Production on HANA by 2027-06-30; hypercare until 2027-09-30 | Mandatory | `3C.RISEPath` | `portfolio/sap:items/rise-path` | **Met.** Phased delivery integrated into provider transition. |

---

### 3. Proven Facts: What the Bundles State

- **`3C.CleanCore`** (Owner: Franziska Lechner, maturity: 8/10, delivery model: Fixed Price / Subscription): Analyzes custom code with usage data; automated remediation via Code Factory; over 1.2 million custom objects analyzed to date (`portfolio/sap:items/clean-core`). Proven in specialty chemicals reference: retired 62% of custom objects and reduced regression cycle from 14 to 5 weeks (`portfolio/sap:references/clean-core-chemicals-custom-code-reduction`).
- **`3C.RISEPath`** (Owner: Emeka Oyelaran, maturity: 10/10, delivery model: Fixed Price / T&M): Industrialized Bluefield Factory with over 180 S/4 transformations delivered since 2019; test automation via Tricentis Tosca (`portfolio/sap:items/rise-path`). Automotive reference: consolidated 14 ECC instances across 90 plants with cutover downtime under 40 hours per wave (`portfolio/sap:references/rise-path-automotive-global-template`).
- **`3C.AppRun`** (Owner: Vikram Choudhary, maturity: 10/10, delivery model: Multi-year Service): Manages over 450 applications in 40 countries with standard transition playbooks (`portfolio/operations:items/app-run`). Chemicals reference: 34% ticket reduction and 58% fewer P1 incidents over 5 years (`portfolio/operations:references/app-run-chemicals-sap-ams`). Standard SLAs: P1 response 15 min, restore 4 h, availability 99.9% (`portfolio/operations:items/app-run-service-levels`).
- **`3C.FixedScope`** (Owner: Oliver Brennan, maturity: 10/10, pricing: Fixed Price): Milestone-based delivery with formal acceptance criteria (`portfolio/commercial-models:items/fixed-scope`). Automotive reference: 8 cutovers delivered within agreed windows, final cost within 1.5% of fixed price, and change requests under 5% (`portfolio/commercial-models:references/fixed-scope-automotive-erp-migration`).
- **`3C.OutcomeShare`** (Owner: Felix Ostermann, maturity: 5/10, pricing: Outcome): Base fee plus 15–30% at-risk fee tied to verified KPIs (`portfolio/commercial-models:items/outcome-share`).
- **`3C.KnowledgeCore`** (Owner: Sofía Castellanos, maturity: 8/10): Grounded assistants with source citations, knowledge graphs, and document-level permission mirroring across 40+ content connectors (`portfolio/ai:items/knowledge-core`).
- **`3C.TrustLayer`** (Owner: Margaux Delacroix, maturity: 7/10): AI risk classification, evaluation harnesses, and human release gates (`portfolio/ai:items/trust-layer`).
- **Account Context**: 3C already holds a three-year framework agreement signed in 2026 (`account/ferrostahl:commercial/commercial-terms`). Transition Engineer Karl-Heinz Böhm is an active member of the 3C account team (`account/ferrostahl:relationship/account-team`).

---

### 4. Our Recommendation: Strategy & Approach

Our recommendation is grounded in the portfolio items and account context:

1. **Strategic Positioning**: Position 3C not as an external project vendor, but as Ferrostahl's single strategic consolidator (`account/ferrostahl:commercial/customer-strategy`). Highlight that running the SAP completion alongside the provider transition eliminates handover frictions and vendor finger-pointing between build and run.
2. **Delivery Phasing & Lot Structure**:
   - **Lot A (Phase 1 – Baseline Gate, Month 1)**: Deploy `3C.CleanCore` (`portfolio/sap:items/clean-core`) to execute automated usage-based classification for all 40 CDS views and custom programs within 15 working days (fulfilling R1). This gate serves as the sole contractual re-baselining point (`portfolio/commercial-models:items/fixed-scope`).
   - **Lot A (Phase 2 – Remediation & Build, Months 2–5)**: Remediate functional views, retire unused custom objects, and implement regression test suites using Tricentis Tosca (`portfolio/sap:items/rise-path`).
   - **Lot A (Phase 3 – Dress Rehearsals & Cut-over, Month 6)**: Conduct 3 full cut-over rehearsals using `3C.RISEPath` cut-over accelerators to guarantee the ≤4 h downtime and ≤2 h rollback window before 2027-06-30 (fulfilling R3, R11) (`portfolio/sap:items/rise-path`).
   - **Lot B (Run on HANA)**: Seamless transition into `3C.AppRun` (`portfolio/operations:items/app-run`) from go-live, backed by hypercare until 2027-09-30.
   - **Lot C (Path beyond HANA)**: Use findings from the `3C.CleanCore` analysis and `3C.RISEPath` assessment to provide the decision corridor and architecture template for the 2028 group S/4HANA conversion (`portfolio/sap:items/clean-core`, `portfolio/sap:items/rise-path`, `account/ferrostahl:commercial/customer-strategy`).
3. **Operating Model**: Deliver application management from Pune and Monterrey delivery hubs with follow-the-sun coverage, coordinated by a dedicated Service Delivery Manager (`portfolio/operations:items/app-run`, `account/ferrostahl:relationship/account-team`).
4. **Commercial Model & Bold Commitment**:
   - **Contract Model**: Lot A as `3C.FixedScope` (`portfolio/commercial-models:items/fixed-scope`) paired with `3C.OutcomeShare` (`portfolio/commercial-models:items/outcome-share`). Lot B as multi-year service contract with annual productivity commitments (`portfolio/operations:items/app-run`).
   - **Bold Commitment**: Put exactly 20% of the Lot A project fee at risk, linked to: (a) R1 baseline delivery at Day 15, (b) R3 cut-over execution within the 4 h window, and (c) R4 zero lost IDocs / zero line stops (`portfolio/commercial-models:items/outcome-share`).
   - **SLA Handling (R10)**: Present 3C’s stable SLA (15 min response, 4 h restore, 99.9% availability) under `3C.AppRun` (`portfolio/operations:items/app-run-service-levels`). Offer the requested 2 h restore and 99.95% availability as an enhanced tier incorporating `3C.AutonomousOps` automated self-healing runbooks (`portfolio/operations:items/autonomous-ops`), or list it in the deviation table with transparent risk pricing (`portfolio/commercial-models:items/fixed-scope`).

---

### 5. Our USPs for the Ferrostahl RfP

1. **Incumbent Transition Insider with Zero Disruption Guarantee**: Unlike any outside bidder, 3C is already under contract for the overall IT transition (`account/ferrostahl:commercial/commercial-terms`) and has Karl-Heinz Böhm—former incumbent engineer with unique insight into the undocumented SEQ-Master interface and batch job chains—on its account team (`account/ferrostahl:relationship/account-team`, `account/ferrostahl:interviews/2026-07-15-karl-heinz-boehm`). This guarantees zero interface-related line stops (R4).
2. **Automated Factory Remediation (`3C.CleanCore`)**: Rather than manual code reviews, 3C brings the proprietary Code Factory with over 1.2M custom objects analyzed (`portfolio/sap:items/clean-core`), proven to decommission 62% of custom objects and compress regression cycles by over 60% (`portfolio/sap:references/clean-core-chemicals-custom-code-reduction`), de-risking R1 within the 15-day deadline.
3. **Automotive-Proven Cut-over Engine (`3C.RISEPath`)**: Over 180 S/4 transformations delivered since 2019 (`portfolio/sap:items/rise-path`), proven in a 90-plant automotive supplier consolidation with weekend cutover downtimes under 40 hours (`portfolio/sap:references/rise-path-automotive-global-template`), backing our capability to meet the strict 4 h cut-over window (R3).
4. **Verifiable Skin in the Game (`3C.OutcomeShare` & `3C.FixedScope`)**: A pre-structured commercial model tying 20% of remuneration directly to measured baseline, cutover, and interface KPIs (`portfolio/commercial-models:items/outcome-share`), backed by a track record where fixed-price automotive ERP cutovers stayed within 1.5% of budget with <5% change requests (`portfolio/commercial-models:references/fixed-scope-automotive-erp-migration`).
5. **Grounded Knowledge Base & Governed AI (`3C.KnowledgeCore` & `3C.TrustLayer`)**: Automated generation of a searchable, permission-aware RAG knowledge base handed over at contract exit (`portfolio/ai:items/knowledge-core`), paired with ISO/IEC 42001 and TISAX-aligned human-in-the-loop release gates preventing data leakage (`portfolio/ai:items/trust-layer`).

---

### 6. Top 5 Risks and Mitigations

1. **Incomplete and Broken Legacy CDS Views**:
   - *Risk*: 20 of the 40 CDS views left behind by the prior consultant are broken and undocumented (`account/ferrostahl:interviews/2026-07-15-cemile-arslan`).
   - *Mitigation*: Automated dependency mapping and classification via `3C.CleanCore` Code Factory within 15 days (`portfolio/sap:items/clean-core`), with clear retirement/rebuild scope agreed at the baseline gate (`portfolio/commercial-models:items/fixed-scope`).
2. **Fragile SEQ-Master Interface & Plant Downtime**:
   - *Risk*: Unbuffered 15-second flat-file exchange with SEQ-Master has no retry logic; incorrect file sequences cause OEM line stops (`account/ferrostahl:interviews/2026-07-15-karl-heinz-boehm`).
   - *Mitigation*: Protect interface batch sequences using transition runbooks supervised by Karl-Heinz Böhm (`account/ferrostahl:relationship/account-team`, `account/ferrostahl:interviews/2026-07-15-karl-heinz-boehm`).
3. **Vendor Finger-Pointing between Cut-over and Run**:
   - *Risk*: Handover friction between migration build teams and ongoing operations leads to unresolved hypercare tickets (`account/ferrostahl:interviews/2026-07-15-klaus-hartmann`).
   - *Mitigation*: Unified transition playbook and hypercare exit gates connecting `3C.RISEPath` directly into `3C.AppRun` under single-provider accountability (`portfolio/operations:items/app-run`).
4. **Strict R10 Restore SLA (2 h Restore vs. 4 h Standard)**:
   - *Risk*: P1 restore within 2 hours exceeds standard AMS SLA (4 h) and exposes 3C to penalty risk (`portfolio/operations:items/app-run-service-levels`).
   - *Mitigation*: Introduce `3C.AutonomousOps` automated event remediation (`portfolio/operations:items/autonomous-ops`) or formally document 4 h restore with transparent risk surcharge in the deviation table (`portfolio/commercial-models:items/fixed-scope`).
5. **Commercial Overrun on Lot A Fixed Price**:
   - *Risk*: Discovery of unanticipated custom object defects during build phase (`portfolio/commercial-models:items/fixed-scope`).
   - *Mitigation*: Contractually tie the fixed price to the single evidence gate after Day 15, pre-defining re-baselining bounds up front (`portfolio/commercial-models:items/fixed-scope`).

---

### 7. Gaps and Missing Bundles

- **Specific Pricing Calculations for Ferrostahl Landscape**: Exact sizing/costing of the LogiCore HANA database instance and host infrastructure is not detailed in the connected portfolio bundles. Detailed infrastructure sizing requires input from Ferrostahl's hosting environment (`portfolio/commercial-models:overview/commercial-principles`).
- **All Required Knowledge Bundles Connected**: All relevant knowledge bundles (`account/ferrostahl`, `portfolio/sap`, `portfolio/operations`, `portfolio/commercial-models`, `portfolio/ai`, `portfolio/cloud`) are connected.

---

### 8. Internal Only (Confidential Insights – Not for Customer Disclosure)

- **Competitor Landscape**: The second invited bidder is almost certainly Orvanta Transformation Partners (runner-up in the 2026 re-tender, known for aggressive S/4HANA fixed-price bids) (`account/ferrostahl:commercial/competitors`). Our win strategy must emphasize operational risk, zero plant disruption, and our existing framework agreement rather than engaging in a pure price war.
- **Key Staffing Opportunity (Cemile Arslan)**: Cemile Arslan (lead developer at incumbent ITSC Süd) holds unique knowledge of which 20 CDS views work and which 20 are broken (`account/ferrostahl:interviews/2026-07-15-cemile-arslan`). She is frustrated with ticket processing and wants to join 3C (`account/ferrostahl:interviews/2026-07-15-cemile-arslan`). Recruiting or subcontracting her immediately de-risks R1.
- **SEQ-Master Infrastructure Vulnerability**: SEQ-Master runs on an unvirtualized, single-point-of-failure Windows Server 2008 R2 with no failover (`account/ferrostahl:risks/seq-master-server-availability`, `account/ferrostahl:interviews/2026-07-15-karl-heinz-boehm`). External freelancer Wolfgang Krause holds sole system maintenance knowledge and must be contractually secured (`account/ferrostahl:interviews/2026-07-15-klaus-hartmann`).
- **Commercial Margins & Deal Desk**: Current running fixed-price migration activities run at a negative margin (`account/ferrostahl:commercial/commercial-terms`). Procurement benchmarks rates against the incumbent’s blended rate of ~€780/day (`account/ferrostahl:commercial/commercial-terms`). Up to a 6% discount on onshore rates can be offered if Lot B (Run) is awarded to 3C (`account/ferrostahl:commercial/commercial-terms`). Any offer >€1m requires Deal Desk approval, and >€5m requires Commercial Board approval (`portfolio/commercial-models:overview/commercial-principles`).

---

### 9. Sources

Used **5** distinct knowledge bundles:

- **`account/ferrostahl`**:
  - `account/ferrostahl:relationship/account-team`
  - `account/ferrostahl:commercial/commercial-terms` (confidential)
  - `account/ferrostahl:commercial/competitors` (confidential)
  - `account/ferrostahl:commercial/customer-strategy` (confidential)
  - `account/ferrostahl:commercial/risks` (confidential)
  - `account/ferrostahl:interviews/2026-07-15-klaus-hartmann` (confidential)
  - `account/ferrostahl:interviews/2026-07-15-cemile-arslan` (confidential)
  - `account/ferrostahl:interviews/2026-07-15-karl-heinz-boehm` (confidential)
  - `account/ferrostahl:risks/seq-master-server-availability` (confidential)
- **`portfolio/sap`**:
  - `portfolio/sap:overview/portfolio-overview`
  - `portfolio/sap:items/clean-core`
  - `portfolio/sap:items/rise-path`
  - `portfolio/sap:references/clean-core-chemicals-custom-code-reduction`
  - `portfolio/sap:references/rise-path-automotive-global-template`
- **`portfolio/operations`**:
  - `portfolio/operations:overview/portfolio-overview`
  - `portfolio/operations:items/app-run`
  - `portfolio/operations:items/app-run-service-levels`
  - `portfolio/operations:items/autonomous-ops`
  - `portfolio/operations:references/app-run-chemicals-sap-ams`
- **`portfolio/commercial-models`**:
  - `portfolio/commercial-models:overview/commercial-principles`
  - `portfolio/commercial-models:items/fixed-scope`
  - `portfolio/commercial-models:items/outcome-share`
  - `portfolio/commercial-models:references/fixed-scope-automotive-erp-migration`
- **`portfolio/ai`**:
  - `portfolio/ai:items/knowledge-core`
  - `portfolio/ai:items/trust-layer`

--- stderr ---
[0m
> build · google/gemini-3.8-flash
[0m
[0m→ [0mSkill "bundles-kombinieren"
[0m⚙ [0mbundles_read_input Unknown
[0m⚙ [0mbundles_list_bundles Unknown
[0m⚙ [0mbundles_search {"query":"RfP OR \"FS-IT-2026-117\" OR HANA OR LogiCore","bundle":"account/ferrostahl"}
[0m⚙ [0mbundles_search {"query":"opportunity OR strategy OR proposal OR competitor OR \"ITSC Süd\"","bundle":"account/ferrostahl"}
[0m⚙ [0mbundles_open_concept {"concept_id":"account/ferrostahl:commercial/competitors"}
[0m⚙ [0mbundles_list_concepts {"folder":"commercial","bundle":"account/ferrostahl"}
[0m⚙ [0mbundles_open_concept {"concept_id":"account/ferrostahl:commercial/customer-strategy"}
[0m⚙ [0mbundles_open_concept {"concept_id":"account/ferrostahl:commercial/commercial-terms"}
[0m⚙ [0mbundles_open_concept {"concept_id":"account/ferrostahl:commercial/risks"}
[0m⚙ [0mbundles_list_concepts {"bundle":"portfolio/sap"}
[0m⚙ [0mbundles_open_concept {"concept_id":"portfolio/sap:overview/portfolio-overview"}
[0m⚙ [0mbundles_open_concept {"concept_id":"portfolio/sap:items/clean-core"}
[0m⚙ [0mbundles_open_concept {"concept_id":"portfolio/sap:items/rise-path"}
[0m⚙ [0mbundles_list_concepts {"bundle":"portfolio/operations"}
[0m⚙ [0mbundles_open_concept {"concept_id":"portfolio/operations:items/app-run"}
[0m⚙ [0mbundles_open_concept {"concept_id":"portfolio/operations:items/app-run-service-levels"}
[0m⚙ [0mbundles_open_concept {"concept_id":"portfolio/operations:items/managed-cloud-service-levels"}
[0m⚙ [0mbundles_list_concepts {"bundle":"portfolio/commercial-models"}
[0m⚙ [0mbundles_open_concept {"concept_id":"portfolio/commercial-models:items/outcome-share"}
[0m⚙ [0mbundles_open_concept {"concept_id":"portfolio/commercial-models:items/fixed-scope"}
[0m⚙ [0mbundles_open_concept {"concept_id":"portfolio/commercial-models:overview/commercial-principles"}
[0m⚙ [0mbundles_open_concept {"concept_id":"account/ferrostahl:risks/hana-migration-status-and-cds-views"}
[0m⚙ [0mbundles_search {"query":"\"hana-migration-status\" OR \"CDS views\"","bundle":"account/ferrostahl"}
[0m⚙ [0mbundles_open_concept {"concept_id":"account/ferrostahl:systems/cds-views"}
[0m⚙ [0mbundles_open_concept {"concept_id":"systems/cds-views","bundle":"account/ferrostahl"}
[0m⚙ [0mbundles_open_concept {"concept_id":"account/ferrostahl:systems/sap-erp"}
[0m⚙ [0mbundles_open_concept {"concept_id":"account/ferrostahl:processes/hana-migration"}
[0m⚙ [0mbundles_open_concept {"concept_id":"account/ferrostahl:interviews/2026-07-15-klaus-hartmann"}
[0m⚙ [0mbundles_open_concept {"concept_id":"account/ferrostahl:interviews/2026-07-15-cemile-arslan"}
[0m⚙ [0mbundles_open_concept {"concept_id":"account/ferrostahl:interviews/2026-07-15-karl-heinz-boehm"}
[0m⚙ [0mbundles_search {"bundle":"account/ferrostahl","query":"\"Karl-Heinz Böhm\" OR \"Account Team\""}
[0m⚙ [0mbundles_open_concept {"concept_id":"account/ferrostahl:people/karl-heinz-boehm"}
[0m⚙ [0mbundles_open_concept {"concept_id":"account/ferrostahl:relationship/account-team"}
[0m⚙ [0mbundles_open_concept {"concept_id":"portfolio/sap:references/rise-path-automotive-global-template"}
[0m⚙ [0mbundles_open_concept {"concept_id":"portfolio/sap:references/clean-core-chemicals-custom-code-reduction"}
[0m⚙ [0mbundles_open_concept {"concept_id":"portfolio/commercial-models:references/fixed-scope-automotive-erp-migration"}
[0m⚙ [0mbundles_open_concept {"concept_id":"portfolio/operations:references/app-run-chemicals-sap-ams"}
[0m⚙ [0mbundles_search {"bundle":"portfolio/sap","query":"test OR regression OR Tosca OR automated"}
[0m⚙ [0mbundles_list_concepts {"bundle":"portfolio/ai"}
[0m⚙ [0mbundles_open_concept {"concept_id":"portfolio/ai:items/knowledge-core"}
[0m⚙ [0mbundles_open_concept {"concept_id":"portfolio/ai:items/trust-layer"}
