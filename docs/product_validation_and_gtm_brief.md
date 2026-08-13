# Product Validation And GTM Brief

Prepared on August 13, 2026.

This brief focuses on the part of the problem that is still unproven after the
initial market and product research:

- how buyers actually operationalize shortage management
- what a first paid pilot would need to deliver
- which capabilities are mandatory versus optional
- what evidence we need before claiming we have a real product

## Core Conclusion

The strongest early commercial motion is **not** "sell a forecasting dashboard."

The strongest early motion is:

> help a shortage-management or planning team prioritize where to act, how fast
> to act, and which medications or regions need intervention first.

That is the behavior that buyers already pay people to do manually.

## What The Latest Evidence Says

## 1. The shortage problem is still operationally severe

- ASHP reported **227 active drug shortages** as of June 2026, trending up for
  the second quarter in a row, though below the Q1 2024 all-time high of 323.
- ASHP reported that **48% of all new shortages in 2026 are sole-source
  products**, which matters because sole-source products are harder to
  substitute.
- ASHP also reported that **16% of active shortages** are controlled
  substances, showing that the shortage problem extends beyond one therapeutic
  class.

### Why this matters for us

- there is enough ongoing pain for a workflow product to matter
- buyers are already triaging shortages as an ongoing process, not a one-off crisis
- a respiratory-focused product can be sold as a beachhead, even though the
  broader shortage market is multi-category

## 2. Respiratory therapeutics do appear in active shortage data

The respiratory angle is not only a disease-burden story. It also shows up in
current shortage tracking:

- ASHP lists **Budesonide Suspension for Inhalation** as a current shortage,
  updated May 12, 2026.
- ASHP also lists **Theophylline 24-Hour Extended Release Capsules and Tablets**
  as a current shortage in 2026.

### Why this matters for us

- we do not need to invent a hypothetical respiratory supply problem
- respiratory medications can be used as a credible shortage-watch category
- the first product can combine demand pressure with live product watch status

## 3. Hospitals already dedicate real labor to shortage response

- ASHP reported that depending on hospital size, pharmacy staff spent up to
  **66 hours per week** mitigating drug shortages in 2024.
- ASHP said that in large hospitals this can equal **1.5 full-time employees**.
- In a 2024 ASHP survey about IV fluid shortages, nearly **85%** of surveyed
  organizations said the shortage had a moderate or critical operational impact,
  and **17%** reported canceling or delaying voluntary surgeries.

### Why this matters for us

- shortage management is a labor and coordination problem, not just a data problem
- workflow and prioritization features may matter as much as forecasting accuracy
- hospital pharmacy teams have a clear time-cost story that can support an ROI case

## 4. Health systems already use shortage teams and structured playbooks

- PSNet’s summary of the ASHP drug shortage guidelines says recommended
  practices include conducting operational assessments, establishing a drug
  shortage team, and communicating with patients and providers.
- ASHP reporting on emergency departments noted that one health system’s drug
  shortages team meets **weekly** to discuss ongoing and impending shortages and
  identify alternatives.
- ASHP reporting on HCA described a coordinated process across **178 hospitals**
  for prioritizing, reducing utilization, moving utilization, and managing
  shortages system-wide.

### Why this matters for us

- there is an existing organizational unit and cadence we can design for
- the product should support recurring review, not only alerting
- the right workflow is team-based and cross-functional

## 5. Buyers need integrated operational data, not just public feeds

ASHP’s recent reporting points to a repeated theme:

- analytics teams are asked practical questions such as:
  - How long until we run out?
  - What alternatives should prescribers use?
  - Do we need to postpone surgeries or procedures?
- the required data are often spread across multiple systems and storage models
- decentralized storage makes it difficult to understand true inventory on hand

ASHP’s licensed shortage data business also shows where integration demand is
headed:

- the ASHP Drug Shortages API is positioned for integration into medication
  management systems, supply-chain optimization solutions, EHRs, and drug
  information resources

### Why this matters for us

- a public-data-only dashboard can be useful for a demo, but it is not enough
  for a durable product
- the moment we want to move from signal to action, we need inventory,
  shipments, ordering, and alternative-therapy context

## What A Buyer Is Actually Hiring Us To Do

## Hospital / health-system job to be done

The buyer is not really asking:

- "Can you forecast respiratory demand?"

They are asking:

- "Which shortage or surge do I need to worry about first?"
- "How many days do I have before this becomes dangerous?"
- "Where is my inventory and what is the real runway?"
- "Which clinicians or departments need to change behavior?"
- "What approved alternative or conservation plan should be activated?"

### Most likely hospital users

- pharmacy buyer / procurement lead
- drug shortage pharmacist or pharmacy operations leader
- shortage response team
- clinical pharmacy analytics lead

## Distributor / manufacturer job to be done

The buyer is not really asking:

- "Can you replace my planning suite?"

They are asking:

- "Which regions are likely to stress first?"
- "Where should I focus limited attention or constrained supply?"
- "How do I distinguish noise from a meaningful localized signal?"
- "Can this become one more trusted input into my existing planning process?"

### Most likely distributor or manufacturer users

- demand planner
- replenishment planner
- allocation manager
- commercial operations analytics lead

## Minimum Lovable Product Requirements

These are the capabilities the first real product likely needs.

## 1. Demand / shortage watchlist

Mandatory:

- state or region risk ranking
- one-click explanation of why risk moved
- live shortage overlay for monitored medications
- configurable thresholds for "watch", "elevated", and "act now"

Why:

- this is the minimum decision-support surface

## 2. Runway and relevance scoring

Mandatory for a real pilot:

- inventory on hand
- shipments and expected deliveries
- usage trend or consumption rate
- days on hand or expected stockout date
- relevance score by facility, department, region, or medication

Why:

- without local runway, teams still have to do the hardest part manually

## 3. Alternative-therapy and action-plan support

Highly desirable:

- approved substitution notes
- shortage response checklist
- team assignments and status tracking
- archived playbooks for recurring shortages

Why:

- ASHP guidelines and reporting both point to shortage management as an
  operational workflow, not just monitoring

## 4. Communications layer

Highly desirable:

- targeted alerts by role or facility
- shortage summary emails or exports
- audit trail of who was notified and when

Why:

- teams struggle to disseminate guidance and avoid broad, noisy communication

## 5. Historical learning and replay

Important:

- what happened last time this shortage or demand spike occurred
- what interventions worked
- what did not

Why:

- recurring shortages are common and organizations should not start from
  scratch every time

## What Should Wait Until Later

- patient-level forecasting
- direct prescribing decision support
- full package-level DSCSA orchestration
- broad multi-therapeutic expansion before one use case works
- high-frequency real-time streaming unless a buyer proves it matters

## Product Validation Questions

These are the highest-value assumptions we still need to validate directly with
buyers.

## 1. Is state-level geography actionable enough?

Possible outcomes:

- yes for distributors and manufacturer planners
- maybe too coarse for hospital operations

What to ask:

- At what level do you make allocation or conservation decisions?
- State, HHS region, market, DC, facility, department, or NDC?

## 2. Does public-data signal change behavior before internal orders do?

Possible outcomes:

- yes, as an early warning layer
- no, if buyers only trust internal usage and order signals

What to ask:

- How early do you need a signal for it to be useful?
- What would make you trust an external signal enough to act?

## 3. Is respiratory the right first wedge?

Possible outcomes:

- yes, because the causal story is clear
- no, if the buyer’s biggest shortage pain is elsewhere

What to ask:

- Which medication classes create the most urgent shortage-management work today?
- Would a respiratory-specific solution be valuable on its own?

## 4. Who owns the budget?

Possible candidates:

- pharmacy operations
- supply chain
- analytics
- finance / transformation
- manufacturer or distributor planning organization

What to ask:

- If this worked, who would sponsor it?
- Which budget would it come from?

## 5. Is the buying trigger labor savings, service level, or shortage mitigation?

Possible outcomes:

- labor savings for hospitals
- service level / allocation for distributors
- supply prioritization for manufacturers

What to ask:

- Which KPI matters most in approving a pilot?

## Pilot Designs

## Pilot A: hospital / health system

### Goal

Reduce shortage-management effort and improve preparedness for respiratory
surges.

### Inputs

- public respiratory and environmental signals
- current shortage data
- facility inventory data
- medication purchasing / delivery data
- approved alternatives or conservation rules

### Outputs

- facility or system watchlist
- respiratory medication priority list
- days-on-hand estimate
- targeted shortage action summaries

### Success metrics

- hours spent per week on monitored shortages
- time from shortage awareness to action plan
- reduction in urgent manual searches for alternatives or inventory
- number of cases with adequate runway before shortage escalation
- user-reported usefulness by pharmacy buyers and shortage team

### Sponsor

- chief pharmacy officer
- pharmacy operations lead
- shortage team lead

## Pilot B: distributor or manufacturer planning

### Goal

Improve localized planning awareness and prioritization under constrained supply.

### Inputs

- public respiratory and environmental signals
- shortage watch data
- internal order, shipment, and backorder data
- region or DC inventory
- product-to-therapy mapping

### Outputs

- regional risk ranking
- constrained-supply attention list
- driver explanation
- scenario mode for smoke, heat, and respiratory activity

### Success metrics

- hotspot precision against subsequent order or backorder stress
- planner time saved in manual exception review
- escalations triggered earlier than prior process
- user trust in ranking and explanations

### Sponsor

- demand planning leader
- supply planning leader
- commercial operations or supply chain analytics lead

## Economic Hypotheses To Test

These are still hypotheses, but they are now grounded in observed workflow pain.

## 1. Labor-savings hypothesis

Because hospitals can spend up to 66 hours per week managing shortages, a tool
that reduces information gathering, prioritization, and communications could
save meaningful pharmacist and buyer time.

## 2. Avoided spend hypothesis

If a system identifies at-risk medications early enough to conserve inventory,
shift utilization, or buy earlier from authorized channels, it may reduce rush
buying, gray-market exposure, and unnecessary substitutions.

## 3. Service-level hypothesis

For distributors or manufacturers, even modest improvement in exception
prioritization may matter because segment operating margins are low and service
failures can be expensive.

## 4. Strategic-value hypothesis

The product can become more valuable when it is used not just for respiratory
medications but also as a repeatable framework for other shortage-prone therapy
areas. However, this should only happen after the first wedge is validated.

## Pricing Hypotheses

These are strategic recommendations, not verified market facts.

## Health-system packaging

Potential shape:

- low-friction pilot fee
- annual subscription by health-system size or facility count
- premium for deeper integrations and shortage workflow modules

## Distributor / manufacturer packaging

Potential shape:

- enterprise platform fee for one planning domain
- premium modules for scenario planning, API access, and additional therapy classes

## What not to do

- price by patient
- pitch only as a generic dashboard seat license
- sell before proving at least one ROI pathway clearly

## Buyer Objections We Should Expect

## 1. "We already have SAP / Kinaxis / an internal analytics team."

Answer direction:

- we are not replacing the planning suite
- we are contributing a specialized respiratory external-signal layer and
  shortage-watch workflow

## 2. "Public data is too coarse."

Answer direction:

- agree that public data alone is not enough for final decisions
- position it as early warning and prioritization
- show how internal inventory or order data closes the loop

## 3. "We do not want another siloed tool."

Answer direction:

- emphasize exports, API pathways, and workflow integration
- avoid building a standalone island if the buyer wants embedded signals

## 4. "How do we know it saves money or improves care?"

Answer direction:

- define pilot KPIs upfront
- measure time saved, earlier interventions, stockout runway, and avoided expedite behavior

## 5. "Why respiratory first?"

Answer direction:

- strongest public-data support
- clearest causal story
- real current respiratory shortage examples
- fast path to a credible pilot

## Recommended Interview Guide

Ask every prospective buyer:

1. Walk me through the last shortage or demand spike that caused real work.
2. Who found the problem first?
3. What data did you need but not have quickly?
4. How did you decide who needed to act?
5. What interventions did you make?
6. What metric told you the response worked or failed?
7. Would a 7-day earlier signal have changed anything?
8. What geography and product granularity is actually actionable for you?
9. What tools or systems do you already use today for shortage awareness, inventory visibility, and action planning?
10. Where do those current tools break down for you: early warning, prioritization, communication, sourcing, or local impact estimation?
11. Which systems would this need to connect to before anyone would trust it?
12. Would you try a lightweight external-signal tool first, or only once it is embedded into existing workflow systems?
13. If this worked, who would buy it and why?

## Recommended Build Sequence From Here

1. Stand up a live public-data pipeline for CDC ARI + weather + AQI + shortage watch.
2. Add a medication watchlist with real respiratory examples such as budesonide.
3. Add explicit "why this moved" auditing and threshold alerts.
4. Design a lightweight internal data contract for inventory, shipments, and usage.
5. Build one pilot view for health systems and one for distributors/manufacturers.
6. Run structured buyer interviews before broadening scope.

## Decision Rules

We should keep leaning in if:

- users say the ranking changes what they review or where they allocate attention
- a buyer can identify a real KPI they would measure in a pilot
- the signal becomes more useful when combined with inventory and shipment data

We should narrow or pivot if:

- users treat the dashboard as interesting but non-actionable
- the buyer only values the product after very heavy integration
- respiratory is not one of the top shortage-management pain areas for target customers

## Curated References

- [ASHP Drug Shortages Statistics](https://www.ashp.org/drug-shortages/shortage-resources/drug-shortages-statistics?os=...)
- [ASHP Budesonide Suspension for Inhalation shortage detail](https://www.ashp.org/drug-shortages/current-shortages/drug-shortage-detail.aspx?id=956)
- [ASHP Current shortage list including theophylline](https://www.ashp.org/drug-shortages/current-shortages/drug-shortages-list?page=All&sort=2)
- [ASHP Annual National Hospital Survey summary](https://news.ashp.org/news/meetingnews/2024/11/01/ashp-annual-national-hospital-survey-explores-clinical-services-formulary-and-inventory-management)
- [ASHP article on 66 hours/week shortage-management burden](https://news.ashp.org/News/ashp-news/2025/06/25/pharmacists-expand-clinical-footprint-across-us-hospitals)
- [ASHP IV fluid shortage survey](https://news.ashp.org/news/ashp-news/2024/11/08/new-ashp-survey-shows-how-hospitals-are-handling-iv-fluid-shortages)
- [PSNet summary of ASHP shortage-management guidelines](https://psnet.ahrq.gov/issue/ashp-guidelines-managing-drug-product-shortages)
- [ASHP shortage resources and tools](https://www.ashp.org/drug-shortages/shortage-resources/guidelines-and-tools)
- [ASHP article on shortage analytics questions at UNC Health](https://news.ashp.org/News/MeetingNews/2024/12/11/dont-overthink-the-data-for-drug-shortage-management)
- [ASHP shortage API licensing page](https://www.ashp.org/products-and-services/ashp-licensing/ashp-drug-shortages)
- [ASHP FDA-funded 2026 initiative on vulnerable medications](https://news.ashp.org/news/ashp-news/2026/04/23/ashp-launches-fda-funded-initiative-to-strengthen-access-to-drugs-in-short-supply)
- [ASHP article on HCA system-wide shortage response](https://news.ashp.org/news/ashp-news/2018/10/11/workshop-examines-drug-shortage-solutions-during-disasters)
- [Cencora ordering systems and replenishment discussion](https://www.sec.gov/Archives/edgar/data/1140859/000114085926000012/cor-20260210_d2.htm)
- [CMS essential medicines buffer-stock payment policy](https://www.cms.gov/medicare/payment/prospective-payment-systems/acute-inpatient-pps/separate-ipps-payment-establishing-maintaining-access-essential-medicines)
