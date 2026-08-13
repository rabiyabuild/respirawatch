# User Workflow And Build Requirements Brief

Last updated: 2026-08-13

## Bottom Line

The strongest first real product is not a generic respiratory-risk dashboard.

It is a **shortage-operations workspace** for a small cross-functional hospital
team that already meets, reviews data, decides mitigations, and communicates
changes.

Public evidence suggests the recurring workflow looks like this:

1. detect an emerging shortage or demand-risk signal
2. quantify local exposure and runway
3. decide mitigation and substitution actions
4. communicate targeted changes
5. track completion and reverse actions later
6. repeat weekly or faster when risk rises

The current repo already covers step 1 well and touches a narrow version of
step 2.

It does **not** yet cover the local runway, task coordination, and historical
playbook layers that make the workflow operationally sticky.

## 1. Who The Real Users Are

The evidence points to a practical hospital user map.

### Primary day-to-day users

- medication buyer or procurement lead
- drug shortage pharmacist
- pharmacy operations leader
- pharmacy analytics or informatics lead
- supply-chain partner supporting pharmacy inventory and receipts

### Secondary users

- clinical pharmacists who need approved alternatives
- department leaders affected by conservation rules
- prescribers receiving targeted guidance

### Executive sponsor

Most likely:

- chief pharmacy officer
- vice president of pharmacy
- system pharmacy operations leader

## 2. What The Team Actually Does Today

The workflow is already real. Our product should compress and improve it rather
than invent a new process.

### Step 1: detect the problem

Common triggers include:

- wholesaler or supplier orders that are not fulfilled
- ASHP or FDA shortage bulletins
- internal buyers noticing constrained package availability
- visible rise in demand for shortage-sensitive medications

Important implication:

The first user is often **not** a forecaster. It is the person closest to
purchasing friction or shortage surveillance.

### Step 2: quantify local exposure

Once a shortage or surge matters, teams need to answer practical questions:

- what inventory is actually on hand
- where that inventory is located
- how fast it is being consumed
- what shipments or receipts are still expected
- how many days of runway remain
- which sites, departments, or prescribers are driving use

This is operationally hard because the data are often split across:

- the EHR
- automated dispensing systems
- central pharmacy or warehouse systems
- wholesaler purchasing systems
- site-level shelf inventory or manual counts
- separate utilization or analytics reports

### Step 3: decide mitigation

The mitigation layer typically includes some combination of:

- conservation rules
- pulling stock into a central pharmacy
- reallocating supply across sites
- selecting approved substitute therapies
- changing package mix or order behavior
- postponing or limiting lower-priority uses when required

### Step 4: communicate targeted changes

The communication job is not just "send an alert."

Teams often need to:

- notify only the departments or prescribers affected
- explain approved alternatives
- document who was told what
- avoid noisy mass messages that do not change behavior

### Step 5: track and reverse actions

Recurring shortages create a memory problem.

Teams need to know:

- what was approved last time
- which tasks are still open
- which EHR or workflow changes were made
- when conservation rules should be removed

That means historical action plans and replay are not nice-to-have features.
They are part of the real job.

## 3. What Data The Product Actually Needs

The workflow evidence suggests five data layers matter most.

### Layer A: external early-warning signal

Use:

- CDC respiratory activity
- weather
- smoke / AQI
- public shortage signals

Status in current repo:

- already present in the demo concept

### Layer B: shortage relevance by medication

Use:

- ASHP or FDA shortage bulletin data
- internal medication watchlists
- normalized medication and package mappings

Status in current repo:

- partially present through `shortage_watch.csv`
- not yet tied to customer-specific package or facility impact

### Layer C: local inventory and incoming supply

Use:

- central pharmacy inventory
- ADC inventory where relevant
- open orders
- wholesaler acknowledgements
- substitutions and backorders
- expected receipts

Status in current repo:

- missing

### Layer D: local consumption and demand context

Use:

- aggregate dispense history
- utilization history
- service-line or department demand
- planned procedure or treatment context where useful

Status in current repo:

- missing

### Layer E: mitigation workflow state

Use:

- approved alternatives
- action plans
- task owners
- communication history
- archived playbooks

Status in current repo:

- missing

## 4. What The Current Repo Already Proves

The current app is already a credible **signal and triage demo**.

From the codebase today, we already have:

- state-level next-week hotspot ranking
- driver transparency for why a state moved up or down
- a shortage overlay
- an operational action CSV download
- an executive-brief text download
- a planner-facing ranking generated from forecast outputs

This shows the repo already supports:

- signal generation
- prioritization
- transparent demo storytelling

Most relevant repo files:

- `src/biopharma_forecast/app.py`
- `src/biopharma_forecast/ops_planner.py`
- `src/biopharma_forecast/models.py`
- `src/biopharma_forecast/data_loaders.py`

It does **not** yet prove:

- facility-level or department-level impact scoring
- days on hand
- expected stockout date
- order / backorder integration
- substitute-therapy workflows
- action assignments and status tracking
- targeted communication logs
- repeatable customer-specific operational data ingestion

One important design clue from the code is that the shared models today only
cover:

- state profile
- weekly external signals
- shortage watch items
- forecast records and a state-level operational plan

They do not yet include persistent entities for:

- inventory positions
- incoming supply
- consumption history
- mitigation tasks
- archived playbooks

So the next product step is structurally clear.

## 5. Best Next Build Move

The cleanest next move is to stay consistent with the current low-integration
architecture and extend the existing CSV-first contract before attempting
heavier live integrations.

### Recommended new pilot-side file contract

Add files like:

- `inventory_positions.csv`
- `incoming_supply.csv`
- `consumption_history.csv`
- `substitution_rules.csv`
- `action_plans.csv`

Why this is the right next step:

- it matches the existing local/upload bundle pattern
- it keeps the first operational pilot low-friction
- it gives us a usable hospital workflow before custom integrations
- it lets us test the product with de-identified or aggregate operational data

### Minimum fields we should model next

For inventory:

- facility or site
- medication concept
- package or NDC where available
- quantity on hand
- unit of measure
- as-of timestamp

For incoming supply:

- supplier or wholesaler
- order identifier
- medication or NDC
- expected receipt date
- quantity expected
- status

For consumption:

- facility or department
- medication concept
- period
- quantity used or dispensed

For mitigation workflow:

- medication or watch item
- action type
- owner
- status
- created date
- due date
- notes

## 6. Functional Product Surfaces We Should Build Next

If we want the app to feel like a real shortage workflow product, the next
screens should likely be:

### 1. Medication watchlist queue

This should answer:

- what matters first
- why it matters
- where the pressure is
- whether there is an active shortage overlay

### 2. Local impact / runway view

This should answer:

- how much inventory is left
- where it sits
- how fast it is moving
- when the next supply arrives
- expected days on hand or stockout date

### 3. Mitigation workspace

This should capture:

- approved substitutions
- conservation steps
- task assignments
- open vs completed actions

### 4. Weekly shortage-review export

This should produce:

- meeting-ready summary
- prioritized items
- current runway
- open decisions
- communication actions

### 5. Historical playbook view

This should show:

- what happened last time
- what actions worked
- what should be reversed now

## 7. Suggested Product Sequence

The evidence and the current codebase suggest a practical sequence.

### Stage 1: external signal and watchlist

Current repo status:

- already working as a demo

### Stage 2: local relevance and runway

Next required step:

- add customer operational CSV contract
- calculate facility or site relevance
- calculate days on hand / stockout timing

### Stage 3: coordination and action tracking

Next required step:

- add mitigation tasks
- add ownership and status
- add weekly review exports that combine signal plus action state

### Stage 4: deeper integration only after KPI proof

Later options:

- wholesaler APIs
- ERP extracts
- EHR-linked utilization
- SMART on FHIR or clinical workflow embedding if truly needed

## 8. What We Should Not Build First

Avoid making the next iteration:

- a patient-level forecasting product
- a full EHR-embedded clinical decision support tool
- a generic replacement for SAP, Kinaxis, or wholesaler platforms
- a fully custom real-time integration project for each customer
- a PHI-heavy architecture before aggregate workflow value is proven

## 9. Practical Product Conclusion

The best interpretation of the evidence is:

> the first real product should help a shortage team move from signal to
> facility-aware action, not from signal to perfect enterprise automation.

That means the next version of the product should behave less like:

- a scorecard

and more like:

- a watchlist
- a runway calculator
- a mitigation tracker
- a shortage-meeting workspace

## Sources

- ASHP Quva BrightStream case study
- ASHP Bluesight CostCheck case study
- ASHP drug shortages statistics and shortage API licensing materials
- ASHP article on emergency department shortage teams meeting weekly
- ASHP article on UNC Health shortage analytics workflow
- ASHP National Survey reporting on operations and technology in hospital
  pharmacy
- PSNet summary of ASHP shortage-management guidelines
- AHRMM webinar description on Texas Children's pharmacy and supply-chain
  collaboration
