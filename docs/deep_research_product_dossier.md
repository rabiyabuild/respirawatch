# Deep Research Product Dossier

Prepared on August 13, 2026.

This document extends the initial evidence brief into the questions that matter
if we want to build a product that is commercially credible, operationally
useful, and implementable beyond a hackathon.

## Bottom Line

The best long-term business is **not** "AI forecasts pharma demand" in the
abstract.

The strongest product is:

> an external demand-sensing and shortage-risk layer for respiratory therapies
> that plugs into existing planning and replenishment workflows.

That position is stronger because:

- respiratory burden is large and geographically uneven
- short-term demand shifts are plausibly affected by weather, smoke, and virus activity
- wholesalers, GPOs, and health systems already run structured planning workflows
- existing enterprise planning platforms already expect external signals
- public data is good enough for a first signal layer, but not for full unit planning

## What The Repo Actually Is Today

The current repo is a **good demo skeleton**, not yet a production-style data
product.

### What already exists

- `src/biopharma_forecast/pipeline.py`
  - transparent weighted state-risk scoring
- `src/biopharma_forecast/app.py`
  - Streamlit dashboard for rankings, drivers, and watch items
- `src/biopharma_forecast/data_loaders.py`
  - local CSV contract for state profiles, weekly signals, and optional shortage overlay
- `src/biopharma_forecast/cli.py`
  - terminal snapshot command
- `README.md`
  - explicitly positions the app as a localized shortage early warning demo

### What is missing

- live ingestion from CDC, NOAA/NWS, EPA, CMS, and FDA
- versioned feature generation and data refresh orchestration
- out-of-sample backtesting and forecast evaluation
- any real customer, facility, or product-level internal data
- SKU or NDC-level recommendation logic
- authentication, access control, and integration into enterprise workflows

### Practical assessment

The current code is well shaped for a hackathon because it proves the UX and
the "driver explanation" concept. The next real milestone is not a fancier
model. It is replacing synthetic inputs with a reproducible state-week data
pipeline.

## The Economics Of The Business

## 1. The market is economically large

- CMS says U.S. prescription drug spending reached **$467.0 billion** in 2024.
- McKesson reported **$336.7 billion** in fiscal 2026 North American
  Pharmaceutical revenue.
- Cencora reported **$285.0 billion** in fiscal 2025 U.S. Healthcare Solutions
  revenue.
- Cardinal Health reported **$204.6 billion** in fiscal 2025 Pharmaceutical and
  Specialty Solutions revenue.

This does **not** mean we should sell a giant "TAM slide." It means the
planning layer around this market is large enough that even small operational
improvements can matter.

There is also evidence that adjacent technology and transaction-support
budgets already exist in this ecosystem. McKesson reported **$5.8 billion** in
fiscal 2026 revenue from its Prescription Technology Solutions segment, which
included third-party logistics and technology services.

## 2. The channel is concentrated

The supply chain is concentrated at multiple levels:

- ASPE describes a supply chain with manufacturers, distributors, pharmacies,
  payers, and PBMs, and notes that products, payments, and information flow
  through distinct intermediaries.
- Pfizer reported that in 2025, its three largest U.S. wholesaler customers
  were McKesson, Cencora, and Cardinal Health, together representing **54%** of
  total revenue.
- McKesson said its ten largest customers accounted for about **73%** of total
  consolidated revenue in fiscal 2026, and CVS alone accounted for about **24%**.
- Cardinal said CVS represented **30%** of fiscal 2025 revenue, and its five
  largest customers represented **43%**.

Implication:

- the buyer universe is small enough to target strategically
- integrations will matter more than broad self-serve distribution
- a successful product likely wins via a few large enterprise relationships

## 3. The operating economics are thin

The wholesale and distribution layer is big, but not fat:

- ASPE estimated wholesaler margins in the retail channel at **$23.4 billion**
  or **6.3%** in 2022, but those are intermediary margins, not public-company
  operating margins.
- Using segment revenue and segment profit reported by the public companies,
  operating margins are roughly:
  - McKesson North American Pharmaceutical: **1.09%**
  - Cencora U.S. Healthcare Solutions: **1.15%**
  - Cardinal Pharmaceutical and Specialty Solutions: **1.10%**

Implication:

- buyers will care a lot about service levels, allocation accuracy, and labor efficiency
- they will dislike anything that increases manual work or inventory without a clear payoff
- pricing should be tied to avoided stockouts, reduced expedite activity, planner productivity, or improved fill performance

## 4. The shortage problem is partly economic, not just technical

FDA and HHS both point to structural market causes:

- FDA says major shortage drivers include manufacturing quality issues,
  production delays, discontinuations, and demand increases.
- FDA's drug shortage task force identified weak incentives to produce
  less-profitable drugs, lack of market rewards for mature quality systems, and
  slow recovery from disruptions as root causes.
- HHS/ASPE says low generic prices, lack of transparency, and concentration
  among middlemen create brittle supply chains with weak incentives for
  resilience.

Implication:

Our product should not promise to "solve drug shortages." It should promise to
help operators **see localized risk sooner and act earlier** inside a brittle
system.

## Buyer And User Map

## Best buyer categories

### 1. Large distributors

Why they matter:

- already operate ordering, replenishment, and allocation systems
- sit across many providers and geographies
- directly exposed to service-level failures and allocation decisions
- concentrated enough to be commercially meaningful

What they already do:

- Cencora says it has invested in electronic ordering systems that provide
  product demand data, inventory replenishment, billing, and real-time price
  and incentive updates.
- Cardinal and McKesson both position themselves as large-scale distributors and
  supply-chain service providers across pharmacies, hospitals, and health
  systems.

Primary user:

- regional demand planner
- inventory/replenishment planner
- shortage or allocation manager

### 2. Health systems and hospital pharmacy operations

Why they matter:

- they experience shortage pain directly
- CMS created a separate payment path for certain small independent hospitals to
  maintain a **6-month buffer stock** of eligible essential medicines effective
  October 1, 2024
- shortage and buffer-stock policies create explicit operational demand for
  planning tools

Primary user:

- pharmacy buyer
- pharmacy operations leader
- shortage response team

### 3. Pharma manufacturers

Why they matter:

- they own upstream supply and allocation decisions
- localized risk signals can help field teams and supply planners decide where
  constrained product should go first

Why they are harder first:

- sales cycle is likely slower
- data integration is heavier
- they may already use enterprise planning platforms and demand richer internal data

Primary user:

- demand planner
- supply planner
- commercial operations or market access analytics lead

### 4. Public health agencies

Why they matter:

- strong mission fit
- good fit for state-level respiratory early warning

Why they are weaker commercial buyers:

- budget and procurement complexity
- lower direct monetization path than distributors or manufacturers

Primary user:

- epidemiology analyst
- preparedness or situational awareness lead

## Recommended beachhead

### Best commercial beachhead

- distributor or manufacturer planning organizations

### Best pilot beachhead

- health system pharmacy operations or a regional specialty distributor

Reason:

- health systems have acute shortage pain and clear operational users
- distributors have the strongest long-run economic upside
- the product can start as a state-risk watch tool for a health system, then
  migrate upstream into distributor or manufacturer workflows

## The User Workflow In Practice

Modern demand planning tools already assume a workflow like this:

1. a planner starts from a consensus demand plan
2. recent signals update the short-term outlook
3. exceptions surface where the risk meaningfully changed
4. the planner reviews top drivers and overrides if needed
5. downstream replenishment, allocation, or supply actions are taken

This is not hypothetical:

- Kinaxis describes demand planning as a cross-functional process led by a
  demand planner and explicitly lists external signals like weather, holidays,
  and economic indicators as inputs.
- SAP IBP's demand sensing process uses internal signals such as deliveries,
  sales orders, promotions, and open orders, plus external signals like
  retailer POS data, inventory, competitor sales, market-share shifts, and
  weather.
- SAP also positions demand sensing as a short-term, regularly scheduled,
  background process that adjusts the near-term forecast for inventory and
  production planning.

Implication:

We should not frame this as a replacement for SAP IBP, Kinaxis, or other
planning systems. We should frame it as:

- a new external signal layer
- a specialized respiratory-risk model
- a planner-facing exception engine
- a feed into existing consensus-planning workflows

## The Best Use Cases

## 1. Regional respiratory allocation watch

User:

- distributor or manufacturer planner

Action:

- watch next-week risk by state or region
- rebalance allocation review toward emerging hotspots
- increase attention on states where respiratory surge and shortage overlay intersect

Why this is good:

- clean to demo
- does not require patient-level data
- fits existing planning logic

## 2. Essential-medicine buffer stock planning

User:

- hospital pharmacy operations

Action:

- prioritize which respiratory drugs or substitute therapies need tighter watch
- align local buffer stock and conservation planning with expected regional risk

Why this is good:

- clear operational action
- supported by CMS policy direction on essential-medicine buffers

## 3. Respiratory surge preparedness view

User:

- public health or emergency preparedness teams

Action:

- monitor rising respiratory risk with weather and smoke context
- coordinate communications or preparedness activities

Why this is good:

- strong public-good story
- easier to defend with public data

## 4. Scenario planning for wildfire smoke or severe heat

User:

- distributor, health system, or public health analyst

Action:

- simulate stronger smoke or weather stress
- see which states move into elevated or high risk

Why this is good:

- visually compelling
- useful even if the exact volume forecast remains unavailable

## What The Product Should And Should Not Be

## What it should be

- a near-term respiratory demand-risk and shortage-pressure system
- a planner-facing workflow tool
- a ranking, alerting, and explanation layer
- a bridge between public external signals and enterprise planning systems

## What it should not be at first

- a national unit forecast for all drugs
- a direct competitor to full-stack S&OP or ERP suites
- a prescribing tool
- a patient-level risk engine
- a "drug shortage predictor" without internal allocation data

## Build In Practice

## Production shape, not just demo shape

### Phase 1: external signal MVP

Goal:

- produce a trustworthy weekly state-risk panel

Data:

- CDC ARI by state
- CDC FluView / NREVSS / RESP-NET context
- NOAA historical weather
- NWS forecast weather
- EPA historical AQI / PM2.5
- Census population context
- FDA shortage overlay
- CMS Part D baseline utilization

Output:

- state x week respiratory risk index
- top drivers
- shortage watch overlay

### Phase 2: semi-closed-loop operations layer

Goal:

- make the signal operational for one real customer

Additional customer data:

- open orders
- shipments
- backorders
- DC or region-level inventory
- therapeutic class to NDC mapping

Output:

- customer-specific allocation watchlists
- recommended review queues
- threshold-triggered alerts

### Phase 3: enterprise planning integration

Goal:

- feed the signal into the planner's existing workflow

Integrations:

- planning platform import
- internal inventory systems
- ordering / replenishment systems
- collaboration tools and alerting

Output:

- signal becomes one of the planner's recurring short-term inputs

## Recommended AWS implementation

### Lean production path

- `Amazon S3`
  - raw and curated source data
- `AWS Glue Data Catalog`
  - table metadata
- `AWS Glue` or Python batch jobs
  - transformations to state-week and drug-class-week panels
- `Amazon Athena`
  - rapid validation and analyst queries
- `Amazon SageMaker`
  - batch training, backtests, and model artifacts
- `Amazon EventBridge Scheduler`
  - recurring source refreshes
- `Streamlit`
  - fast UI for demo or internal pilot

### If internal healthcare data is added later

- `AWS Lake Formation`
  - row- and cell-level access controls and auditability
- `AWS HealthLake`
  - only if the product later ingests FHIR clinical data and needs a managed,
    HIPAA-eligible health data store

### Why this is the right build path

- it matches the current repo's simple batch orientation
- it keeps the first system understandable
- it avoids overbuilding before we know the real buyer

## Compliance And Integration Constraints

## 1. Avoid PHI for as long as possible

The best first version does **not** need PHI. State-level public data plus
customer inventory or order data is enough to prove operational value.

Why that matters:

- easier procurement
- easier demo defense
- much lower privacy and governance burden

## 2. If we expand into lot or package-level operations, DSCSA matters

FDA says DSCSA is driving an interoperable electronic system for tracing certain
prescription drugs at the package level through the supply chain.

Implication:

- if the product ever touches lot/package traceability, returns, or product
  verification workflows, DSCSA requirements become design constraints
- that is a later-stage integration problem, not an MVP requirement

## 3. Enterprise adoption depends on fitting existing planner systems

This matters more than model novelty.

Cencora's public filings explicitly mention:

- electronic ordering systems
- product demand data
- inventory replenishment
- real-time price and incentive updates

That is the real world we need to plug into. If we cannot fit into an existing
ordering or planning workflow, we will struggle even with a good model.

## Product Economics And Monetization

## Economic logic

Because buyers operate in thin-margin environments, the product has to justify
itself through a small number of concrete gains:

- fewer localized stockouts
- fewer emergency transfers or expedited shipments
- better service levels under constrained supply
- better buffer-stock deployment
- less planner time spent manually scanning weak signals

## Likely pricing model

Most credible near-term model:

- enterprise pilot fee
- annual platform fee by organization or planning domain
- optional premium for internal-data integrations or scenario modules

Least credible near-term model:

- take rate on drug spend
- per-patient pricing
- broad self-serve seat model

## How to prove ROI

### Distributor ROI scorecard

- hotspot precision: how often high-risk states actually saw order or allocation stress
- expedited shipment reduction
- reduced manual review time
- improved fill-rate or backorder management in monitored regions

### Health system ROI scorecard

- reduction in emergency substitution or rush procurement effort
- better targeting of buffer inventory
- fewer therapy delays or canceled procedures tied to shortage-sensitive drugs

### Manufacturer ROI scorecard

- faster identification of geographic surge pressure
- improved constrained-supply allocation decisions
- field planning or customer communication lead time

## Competitive Landscape

This market already has strong incumbents.

Examples:

- SAP IBP includes demand planning, demand sensing, scenario planning, and
  short-term forecast adjustment.
- Kinaxis positions demand planning around forecast accuracy, short-term demand
  sensing, explainability, and integration of external signals such as weather.

That means our defensible position is not "we invented demand sensing."

It is:

- respiratory-specific external signal intelligence
- public-data-first startup value
- faster deployment for a narrow use case
- better explainability around environmental and surveillance drivers

## Strategic Recommendation

Position this as one of two things:

### Option A: best hackathon and early product story

> A respiratory demand-risk and shortage-pressure signal that helps planners see
> where next-week stress is building before local supply strain becomes obvious.

### Option B: best enterprise positioning

> A specialized external demand-sensing module for respiratory therapies that
> integrates into existing distributor, manufacturer, and health-system planning
> workflows.

Option B is the better long-term business. Option A is the better immediate
demo line. We should use Option A in the presentation and build toward Option B
in the roadmap.

## Recommended Next Build Steps

1. Replace synthetic weekly respiratory inputs with CDC ARI state-week data.
2. Build a NOAA or NWS aggregation script to create weather features at state-week grain.
3. Add EPA historical AQI or PM2.5 at county level and aggregate to state-week.
4. Add one real shortage overlay from FDA data.
5. Add one baseline utilization layer from CMS Part D.
6. Backtest a simple baseline against at least one full respiratory season.
7. Add an alert threshold and "why it moved" audit trail to the app.

## Questions We Still Need To Answer

These are the most important unanswered product questions:

- Which buyer do we actually want first: distributor, health system, or manufacturer?
- What operational action should the alert trigger?
- What time horizon matters most in practice: 3 days, 7 days, or 14 days?
- What is the minimum internal data needed to move from signal to action?
- At what granularity does a buyer care: state, HHS region, DC, customer, or NDC?

## Go / No-Go Criteria

We should keep investing if:

- external signals improve hotspot detection versus seasonal naive baselines
- users say the dashboard changes what they review or where they allocate attention
- the workflow can fit inside an existing planning or pharmacy operations process

We should narrow or rethink if:

- the signal is only interesting but not actionable
- users need internal order and inventory data immediately for any value
- state-level geography is too coarse to drive decisions
- the model cannot beat simple seasonal and lag baselines

## Curated References

- [Verified hackathon evidence in this repo](./verified_hackathon_evidence.md)
- [CMS National Health Expenditure Fact Sheet](https://www.cms.gov/data-research/statistics-trends-and-reports/national-health-expenditure-data/nhe-fact-sheet)
- [McKesson FY2026 10-K](https://www.sec.gov/Archives/edgar/data/927653/000092765326000069/mck-20260331.htm)
- [McKesson segment detail table](https://www.sec.gov/Archives/edgar/data/927653/000092765326000069/R112.htm)
- [Cencora FY2025 segment results](https://www.sec.gov/Archives/edgar/data/1140859/000114085925000128/exhibit991-q42025.htm)
- [Cencora business overview and ordering systems](https://www.sec.gov/Archives/edgar/data/1140859/000114085926000012/cor-20260210_d2.htm)
- [Cardinal Health FY2025 10-K](https://www.sec.gov/Archives/edgar/data/721371/000072137125000079/cah-20250630.htm)
- [Pfizer 2025 U.S. wholesaler concentration table](https://www.sec.gov/Archives/edgar/data/78003/000007800326000026/R26.htm)
- [FDA Drug Shortages FAQ](https://www.fda.gov/drugs/drug-shortages/frequently-asked-questions-about-drug-shortages)
- [FDA Drug Shortages root causes report](https://www.fda.gov/drugs/drug-shortages/report-drug-shortages-root-causes-and-potential-solutions)
- [FDA DSCSA overview](https://www.fda.gov/drugs/drug-supply-chain-integrity/drug-supply-chain-security-act-dscsa)
- [HHS / ASPE policy considerations on shortages and supply chain vulnerabilities](https://aspe.hhs.gov/reports/preventing-shortages-supply-chain-vulnerabilities)
- [HHS / ASPE supply chain stakeholder overview](https://aspe.hhs.gov/reports/prescription-drug-supply-chains)
- [HHS / ASPE intermediary margins report](https://aspe.hhs.gov/reports/margins-retail-channel)
- [CMS essential medicines buffer stock payment page](https://www.cms.gov/medicare/payment/prospective-payment-systems/acute-inpatient-pps/separate-ipps-payment-establishing-maintaining-access-essential-medicines)
- [SAP IBP demand sensing overview](https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/09154e4f345c46edb1d74f782be4d9bd/c4143c55a5ef9a2de10000000a174cb4.html)
- [SAP IBP demand sensing process](https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/feae3cea3cc549aaa9d9de7d363a83e6/26578154c2652357e10000000a44176d.html)
- [Kinaxis demand planning FAQ](https://www.kinaxis.com/en/demand-planning-faqs)
- [Kinaxis demand planning](https://www.kinaxis.com/en/solutions/demand-planning?language=en)
- [AWS healthcare analytics reference architecture](https://docs.aws.amazon.com/wellarchitected/latest/healthcare-industry-lens/healthcare-analytics-reference-architecture.html)
- [AWS Lake Formation](https://docs.aws.amazon.com/lake-formation/latest/dg/what-is-lake-formation.html)
- [AWS HealthLake documentation](https://docs.aws.amazon.com/healthlake/)
- [Amazon EventBridge Scheduler](https://docs.aws.amazon.com/eventbridge/latest/userguide/using-eventbridge-scheduler.html)
