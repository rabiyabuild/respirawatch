# Technical Feasibility And Data Strategy Brief

Last updated: 2026-08-13

## Bottom Line

The product is technically feasible in two clearly different forms:

1. a public-data respiratory demand-risk and shortage-watch product we can build now
2. a real operational decision system that also needs internal inventory, order, and utilization data

That distinction matters.

The public-data version is enough for a strong hackathon demo and an early
signal product.

The operational version is what creates durable enterprise value.

The path to a solid product is:

- start with public respiratory, weather, air-quality, and shortage signals
- add one customer's internal operational data contract
- normalize medications across clinical and package-level identifiers
- build runway, watchlist, and action-plan workflows
- integrate into existing planning or pharmacy operations processes

## What The Current Repo Already Proves

The current codebase is a credible demo scaffold, not yet a deployable
operations product.

Today it already shows:

- a Streamlit application for a respiratory demand-risk story
- a transparent scoring pipeline
- local CSV contracts for state profiles, weekly signals, and shortage overlays
- a CDC-backed bundle builder for respiratory activity data
- a CLI snapshot for fast validation

The repo does **not** yet prove:

- live weather and AQI ingestion end to end
- historical backtesting against real operational outcomes
- real customer inventory or order integration
- robust medication normalization across clinical concepts and package SKUs
- enterprise auth, auditing, or production monitoring

In other words:

> the repo already proves the UX and scoring concept, but not yet the
> operational data layer that would make customers change behavior

## Core Product Reality

### What public data can do well

Public data can support:

- next-week respiratory demand-pressure scoring
- geographic hotspot ranking
- smoke, weather, and respiratory-surge scenario views
- shortage context overlays for watched therapies

Public data cannot, by itself, support:

- exact NDC-level demand forecasts
- facility-level days-on-hand decisions
- allocation logic across customers or distribution centers
- automated replenishment recommendations

So the product architecture should be designed around a staged truth:

- **phase 1** creates situational awareness
- **phase 2** creates actionable operational prioritization

## The Data Strategy

### 1. External signal layer

This is the signal layer we can build with low friction:

- CDC respiratory activity and related surveillance
- CDC wastewater trends where useful
- NOAA and National Weather Service weather data
- AirNow or EPA air-quality data
- FDA or ASHP shortage data
- Census population and baseline geographic context
- CMS Part D or other public prescribing baselines where needed

This layer should answer:

- where respiratory pressure is rising
- how fast it is changing
- which watched therapies may deserve extra attention

### 2. Internal operational layer for a hospital or health-system pilot

This is the minimum internal data needed to make the product operationally
useful:

- central pharmacy inventory on hand
- unit or ADC inventory where relevant
- open purchase orders
- wholesaler acknowledgements, substitutions, and backorders
- expected receipts and late receipts
- historical dispense or issue quantities
- administration or utilization signals where available
- formulary alternatives and approved substitution pathways
- shortage playbooks and communication templates

This layer should answer:

- how much do we actually have
- how quickly are we consuming it
- what is the real runway
- what can we substitute
- who needs to act first

### 3. Internal operational layer for a distributor or manufacturer pilot

This is the corresponding minimum for an upstream planning pilot:

- open customer orders
- shipment history
- backorders
- allocation status
- DC or region-level inventory
- expected replenishment dates
- product hierarchy and therapy mapping
- customer geography mapping
- service-level targets
- substitution or alternate-SKU logic

This layer should answer:

- which geographies and customers are most exposed
- where constrained inventory should be reviewed first
- whether emerging respiratory hotspots are visible early enough to matter

## Canonical Data Model We Should Use

The product needs one canonical model that can join public signals to internal
operations without forcing every source into the same original format.

### Dimension 1: time

Use:

- daily grain for weather, AQI, and some operational data
- weekly grain for respiratory surveillance and forecast summaries

Keep both a raw event date and a normalized analysis week.

### Dimension 2: geography

Support multiple levels from the start:

- state
- county or metro if public data supports it
- facility
- customer
- distribution center
- region or territory

The product should never assume state-level is the final operational grain.
State-level is the easiest starting point, not the end state.

### Dimension 3: medication identity

This is one of the most important design choices.

Use two linked identity layers:

- a **clinical concept layer** for therapeutic reasoning
- a **package or SKU layer** for procurement and operations

Recommended mapping:

- `RxNorm` or `RXCUI` for normalized clinical drug concepts
- `NDC` or `package_ndc` for operational package-level product identity

Why:

- RxNorm provides normalized drug names and links to many drug vocabularies
  commonly used in pharmacy systems.
- RxNorm links National Drug Codes to specific products and is updated weekly
  and monthly.
- FDA's NDC Directory is updated daily and is the authoritative product
  listing layer for labeled drug products.
- The openFDA NDC endpoint and drug shortage endpoint expose harmonized fields
  such as `rxcui`, `product_ndc`, and `package_ndc`, which can make crosswalks
  easier to automate.

Practical implication:

- use `RxNorm` for watchlists, class-level rollups, and substitute-therapy logic
- use `NDC` for inventory, orders, receipts, shortages, and package-level
  procurement decisions

## Standards And Integration Patterns

## 1. Clinical medication interoperability is better standardized than supply data

For clinical medication data, mainstream standards are real and usable.

The current HL7 FHIR and US Core ecosystem already gives us:

- `MedicationRequest` for prescribed or ordered medications
- `MedicationDispense` for dispensed medications
- `MedicationAdministration` for administered medications

US Core's MedicationRequest profile explicitly meets the USCDI Medications data
class and sets minimum expectations for retrieving and exchanging patient
medication prescriptions and orders.

AWS HealthLake supports FHIR R4 and supports resource types including
`MedicationRequest`, `MedicationDispense`, and `MedicationAdministration`.

That means:

- if we later ingest clinical medication data, there is a credible standards
  path
- patient-level medication orders, dispenses, and administrations can live in a
  FHIR R4 environment

## 2. Inventory interoperability is much less mature

This is the most important standards insight in the whole brief.

FHIR does now include `InventoryReport` and `InventoryItem`, but:

- `InventoryReport` is a FHIR R5 resource with maturity level 0 and Trial Use
- `InventoryItem` is a FHIR R5 resource with maturity level 0 and Draft status
- both are newer supply resources and did not exist in FHIR R4
- AWS HealthLake today supports FHIR R4, not FHIR R5

That means:

> we should not wait for "FHIR inventory interoperability" to make the product
> real

For an initial pilot, inventory and procurement data should come from:

- ERP exports
- wholesaler files or APIs
- pharmacy purchasing systems
- warehouse systems
- ADC reports
- scheduled CSV or database extracts

This is a strong reason to keep:

- clinical data in a FHIR-capable lane if needed
- operational supply data in a lakehouse or warehouse lane

## 3. Supply movement standards exist, but they do not eliminate the integration work

FHIR R4 and HealthLake support `SupplyDelivery` and `SupplyRequest`, which can
help represent some supply events.

However, they are not enough to solve the broader inventory and allocation
problem by themselves.

The operational product still needs business logic around:

- inventory aggregation
- substitutions
- backorder interpretation
- days-on-hand calculations
- shortage watchlists
- customer or site prioritization

So even when standards exist, the actual product value is in normalization,
joining, scoring, and workflow.

## 4. Shortage data source strategy

The product should separate:

- a free baseline shortage source
- a richer operational shortage source

### FDA and openFDA

FDA's drug shortage database reflects national shortages that FDA is aware of
and is working to mitigate.

The openFDA drug shortage API:

- covers 2012 through at least July 9, 2026 in the current endpoint snapshot
- updates daily
- exposes harmonized fields such as `rxcui`, `product_ndc`, and other linked
  identifiers

This makes FDA and openFDA the best free baseline for:

- public shortage overlays
- historical shortage backfills
- identifier harmonization

### ASHP

ASHP's shortage system is broader and more operationally useful for provider
workflows.

ASHP says:

- it often lists more shortages than FDA
- it includes practitioner-focused management information
- its licensed API is updated daily
- it includes alternative therapy recommendations

Recommendation:

- use FDA or openFDA in the public and free tier
- use ASHP's licensed API when we need provider-facing shortage operations,
  alternative therapies, or higher workflow value

## 5. DSCSA should stay out of the MVP unless the buyer explicitly needs it

DSCSA matters if we move into package-level tracing, verification, or trading
partner workflows.

FDA says DSCSA is about achieving interoperable, electronic identification and
tracing of certain prescription drugs at the package level across the supply
chain.

FDA also says:

- product tracing, product identifier, authorized trading partner, and
  verification requirements apply to manufacturers, repackagers, wholesale
  distributors, and dispensers
- FDA recommends the `GS1 EPCIS` standard to enable secure, interoperable,
  electronic data exchange for the enhanced requirements

GS1 describes EPCIS as its flagship data-sharing standard for visibility events
across organizations and supply chains, and the standard has stable artifacts
for JSON, XML, and OpenAPI representations.

Practical implication:

- DSCSA and EPCIS are a **later-stage architecture lane**
- they are relevant if the product expands into lot, package, chain-of-custody,
  verification, or suspect-product workflows
- they are **not required** for the respiratory demand-sensing and shortage
  prioritization MVP

## Real-World Integration Patterns We Should Expect

AWS's healthcare analytics reference architecture is a good reality check.

AWS explicitly describes healthcare analytics platforms as needing to support
mixed protocols such as:

- bulk data transfers
- secure FTP
- HL7v2 over MLLP
- standard FHIR web services

This is exactly the product reality we should plan for.

A serious pilot will likely ingest data through a mix of:

- public HTTP APIs for external signals
- scheduled file drops for purchasing and inventory data
- FHIR APIs for clinical medication data where available
- internal database extracts from ERP or pharmacy systems

The product should therefore treat "integration" as a first-class requirement,
not as cleanup work after the model is built.

## Recommended AWS Build Path

## Phase 1: public-data signal product

Use a simple lakehouse path:

- `EventBridge Scheduler` for recurring jobs
- Python batch jobs or `AWS Glue` for ingestion and transforms
- `Amazon S3` for raw and curated data
- `AWS Glue Data Catalog` for metadata
- `Amazon Athena` for analytics queries
- a small scoring job to produce the latest risk tables
- the app layer on top of those outputs

Why this is the right start:

- low operational overhead
- easy to explain in a hackathon
- compatible with later expansion
- keeps PHI out of the first version

## Phase 2: add internal operational data

Continue using the lakehouse path, but add:

- source-specific ingestion jobs
- medication crosswalk tables
- customer or facility master data
- runway calculation tables
- user roles and access filters

This is the phase where value moves from "interesting signal" to
"decision-support system."

## Phase 3: add clinical FHIR data only if needed

If the pilot later needs patient-level medication data, HealthLake becomes
useful.

Use `AWS HealthLake` when we need:

- a managed FHIR R4 data store
- standard FHIR APIs
- SMART on FHIR or patient-access style interoperability
- FHIR-based analytics access with Athena

Do **not** use HealthLake as the first home for all operational supply-chain
data.

Instead:

- keep clinical FHIR data in HealthLake
- keep supply and planning data in S3 plus Glue plus Athena
- join them through controlled dimensional tables

## Security, Compliance, And Governance

## 1. Avoid PHI for as long as possible

The best early product does not require PHI.

A customer can get value from:

- external respiratory signals
- inventory
- purchasing data
- shortage data
- formulary and substitution metadata

without exposing identifiable patient information.

This reduces:

- contracting burden
- compliance scope
- integration time
- internal customer resistance

## 2. If PHI is stored on AWS, the compliance bar changes

AWS HealthLake is HIPAA eligible.

AWS also states that if protected health information is stored on AWS, a
Business Associate Agreement is required.

This is a useful design rule:

- do not ingest PHI until it is truly needed for the pilot KPI
- when PHI is needed, design around BAA, auditability, and least-privilege

## 3. Use Lake Formation for fine-grained access control

Lake Formation supports:

- column-level security
- row-level security
- cell-level security

That makes it a good fit for:

- separating customer or region views
- restricting sensitive operational data
- limiting which users can see which facilities, products, or organizations

## 4. Preserve lineage and auditable access from the beginning

AWS's healthcare analytics guidance explicitly calls for:

- raw data retention
- lineage and traceability
- encryption at rest and in transit
- centralized cataloging
- audit logging for sensitive access

Even if the first customer data is not PHI, these are still the right habits.

They protect us against:

- "where did this number come from?"
- silent schema drift
- broken joins across medication or geography tables
- disputes about whether the signal was fresh enough to act on

## Monitoring And Production Operations

## 1. Monitoring needs to cover data pipelines and model usefulness

We need monitoring on two layers:

- **data operations**
- **forecast utility**

Data operations checks:

- source freshness
- row-count changes
- missing geography values
- failed crosswalk coverage
- late or revised CDC updates
- inventory feed delays

Forecast utility checks:

- hotspot hit rate
- lead time to action
- override frequency
- stale watchlists
- pilot-specific KPI impact

## 2. Do not default to SageMaker Model Monitor in 2026 planning

This is a notable current-state change.

AWS states that new customer access to `Amazon SageMaker Model Monitor` closed
on **July 30, 2026**, although existing customers can continue using it.

Recommendation:

- do not make Model Monitor a required dependency for new deployments
- prefer scheduled evaluation jobs, Athena checks, CloudWatch alarms, and
  custom KPI reports unless we already know the customer can use Model Monitor

## Evaluation Strategy

The product needs different metrics by maturity level.

### Public-signal stage

Measure:

- hotspot precision
- calibration of risk bands
- directional accuracy of week-over-week change
- signal freshness
- geography coverage

### Hospital operational pilot

Measure:

- hours spent per week on monitored shortages
- time from awareness to action plan
- number of monitored products with adequate runway before escalation
- reduction in avoidable manual data gathering
- user trust in the watchlist and runway view

### Distributor or manufacturer operational pilot

Measure:

- time to identify emerging hotspots
- service-level preservation during respiratory spikes
- expedited order frequency
- backorder days for watched therapies
- usefulness of hotspot ranking in allocation review

The point is not only whether the model is "accurate."

The point is whether the model changes action in time to matter.

## Product Design Implications

These research findings change what we should build.

The first paid version should not be just:

- a map
- a forecast score
- a dashboard of public data

It should be a workflow surface with:

- a prioritized watchlist
- reason codes and driver transparency
- runway or exposure estimates
- substitute or action context
- exports, alerts, or simple integrations into existing planning routines

This is consistent with what shortage teams already do in practice:

- gather dispersed data
- assess exposure
- decide who acts
- communicate the plan

## Recommended Implementation Sequence

1. Replace every remaining synthetic external signal we can with live CDC,
   weather, and AQI sources.
2. Build the medication identity layer:
   `therapy -> RxNorm -> NDC -> watched package set`.
3. Define one pilot-specific internal data contract:
   hospital or distributor, not both at once.
4. Add operational views:
   runway, open-order stress, backorder exposure, action watchlist.
5. Capture overrides and actions so the product can learn from decisions, not
   only from public data.
6. Add deeper system integrations only after we can show one repeatable KPI
   win.
7. Enter DSCSA and EPCIS only if the buyer pulls us into package-level
   traceability or verification workflows.

## Decision Rules

### Strong decisions

- start with external signals plus shortage context
- normalize medications with both RxNorm and NDC
- integrate inventory and orders through practical operational feeds
- keep clinical FHIR data optional until needed
- keep DSCSA out of scope unless the use case demands it

### Weak decisions

- promising exact NDC demand with public data only
- waiting for perfect inventory interoperability standards
- treating FHIR as the primary answer to every supply-chain problem
- adding PHI before the buyer KPI requires it
- pretending the app replaces SAP, Kinaxis, ERP, or wholesaler systems

## Most Important Open Questions

1. For the first real buyer, what is the minimum useful geography:
   state, metro, facility, DC, or customer?
2. For the first real buyer, which medications belong on the monitored
   respiratory watchlist?
3. Which internal fields are easiest to obtain first:
   inventory, purchase orders, backorders, dispense history, or all of them?
4. Will the first pilot KPI be labor savings, earlier action, buffer-stock
   targeting, or service-level preservation?
5. Does the buyer need provider-facing shortage alternatives, which would make
   ASHP licensing more valuable?

## Sources

- Current repo state:
  - `README.md`
  - `src/biopharma_forecast/app.py`
  - `src/biopharma_forecast/pipeline.py`
  - `src/biopharma_forecast/cdc_nrevss.py`
- [AWS Healthcare analytics reference architecture](https://docs.aws.amazon.com/wellarchitected/latest/healthcare-industry-lens/healthcare-analytics-reference-architecture.html)
- [AWS Healthcare analytics characteristics](https://docs.aws.amazon.com/wellarchitected/latest/healthcare-industry-lens/healthcare-analytics.html)
- [AWS Glue Data Catalog](https://docs.aws.amazon.com/glue/latest/dg/catalog-and-crawler.html)
- [AWS Glue crawler behavior](https://docs.aws.amazon.com/glue/latest/dg/add-crawler.html)
- [AWS EventBridge Scheduler schedule management](https://docs.aws.amazon.com/scheduler/latest/UserGuide/managing-schedule.html)
- [AWS HealthLake overview](https://docs.aws.amazon.com/healthlake/latest/devguide/what-is.html)
- [AWS HealthLake FHIR R4 support](https://docs.aws.amazon.com/healthlake/latest/devguide/reference-fhir.html)
- [AWS HealthLake supported resource types](https://docs.aws.amazon.com/healthlake/latest/devguide/reference-fhir-resource-types.html)
- [AWS HealthLake profile validations](https://docs.aws.amazon.com/healthlake/latest/devguide/reference-fhir-profile-validations.html)
- [AWS HealthLake import jobs](https://docs.aws.amazon.com/healthlake/latest/devguide/importing-fhir-data.html)
- [AWS HealthLake and Athena integration](https://docs.aws.amazon.com/healthlake/latest/devguide/integrating-athena-getting-started.html)
- [AWS HealthLake compliance validation](https://docs.aws.amazon.com/healthlake/latest/devguide/compliance.html)
- [AWS HealthLake FAQs](https://aws.amazon.com/healthlake/faqs/)
- [AWS Lake Formation data filters](https://docs.aws.amazon.com/lake-formation/latest/dg/data-filtering.html)
- [Amazon SageMaker Model Monitor](https://docs.aws.amazon.com/sagemaker/latest/dg/model-monitor.html)
- [HL7 FHIR MedicationRequest](https://hl7.org/fhir/medicationrequest.html)
- [HL7 FHIR MedicationDispense](https://www.hl7.org/fhir/R4/MedicationDispense.html)
- [HL7 FHIR MedicationAdministration](https://hl7.org/fhir/medicationadministration.html)
- [HL7 FHIR SupplyDelivery](https://fhir.hl7.org/fhir/supplydelivery.html)
- [HL7 FHIR InventoryReport](https://fhir.hl7.org/fhir/inventoryreport.html)
- [HL7 FHIR InventoryItem](https://fhir.hl7.org/fhir/inventoryitem.html)
- [US Core MedicationRequest Profile](https://hl7.org/fhir/us/core/StructureDefinition-us-core-medicationrequest.html)
- [US Core MedicationDispense Profile](https://hl7.org/fhir/us/core/STU6/StructureDefinition-us-core-medicationdispense.html)
- [RxNorm overview](https://www.nlm.nih.gov/research/umls/rxnorm/index.html)
- [RxNorm source information and NDC linking](https://www.nlm.nih.gov/research/umls/rxnorm/sourcereleasedocs/rxnorm.html)
- [RxNorm files and release cadence](https://www.nlm.nih.gov/research/umls/rxnorm/docs/rxnormfiles.html)
- [FDA Drug Shortages](https://www.fda.gov/drugs/drug-safety-and-availability/drug-shortages)
- [openFDA drug shortages endpoint](https://open.fda.gov/apis/drug/drugshortages/)
- [FDA and ASHP shortage parameter differences](https://www.ashp.org/drug-shortages/current-shortages/fda-and-ashp-shortage-parameters)
- [ASHP Drug Shortages API licensing page](https://www.ashp.org/products-and-services/ashp-licensing/ashp-drug-shortages)
- [ASHP drug shortages FAQ](https://www.ashp.org/drug-shortages/current-shortages/drug-shortages-faqs)
- [ASHP guideline and tool hub](https://www.ashp.org/drug-shortages/shortage-resources/guidelines-and-tools)
- [ASHP shortage analytics case report](https://news.ashp.org/News/MeetingNews/2024/12/11/dont-overthink-the-data-for-drug-shortage-management)
- [FDA DSCSA overview](https://www.fda.gov/drugs/drug-supply-chain-integrity/drug-supply-chain-security-act-dscsa)
- [FDA DSCSA law and policies](https://www.fda.gov/drugs/drug-supply-chain-security-act-dscsa/drug-supply-chain-security-act-law-and-policies)
- [FDA DSCSA interoperable exchange guidance](https://www.fda.gov/regulatory-information/search-fda-guidance-documents/dscsa-standards-interoperable-exchange-information-tracing-certain-human-finished-prescription-drugs)
- [FDA DSCSA product tracing FAQ](https://www.fda.gov/drugs/drug-supply-chain-security-act-dscsa/drug-supply-chain-security-act-product-tracing-requirements-frequently-asked-questions)
- [GS1 reference library](https://ref.gs1.org/)
- [GS1 EPCIS and CBV standard artifacts](https://ref.gs1.org/standards/epcis/2.0.0/artefacts)
- [GS1 EPCIS overview](https://www.gs1.org/standards/epcis)
