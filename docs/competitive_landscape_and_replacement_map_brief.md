# Competitive Landscape And Replacement Map Brief

Last updated: 2026-08-13

## Bottom Line

The strongest judge-defense position is **not**:

> "No one is doing anything here."

That is too easy to challenge.

The stronger, more honest position is:

> Hospitals already use a mix of shortage data, internal systems, spreadsheets,
> and niche workflow tools, but those tools still leave a gap between external
> respiratory risk signals and the shortage team’s next action.

That gives us a much cleaner wedge:

> a respiratory-specific external demand-risk and shortage-watch layer that
> plugs into existing shortage and planning workflows

## Replacement Map At A Glance

| Category | What buyers use today | What it does well | What it misses relative to our wedge | Best positioning response |
| --- | --- | --- | --- | --- |
| Manual shortage workflow | shortage teams, spreadsheets, email, recurring meetings, cross-checking internal systems | captures local context and immediate mitigation tasks | fragmented, reactive, and labor-heavy | we reduce scanning, reconciliation, and "where do we look first" effort |
| Shortage data sources | ASHP and FDA shortage information | trusted shortage intelligence and clinical guidance | no standalone respiratory external-risk layer or next-week regional prioritization | partner/input, not replacement |
| Facility shortage tools | Bluesight CostCheck + Shortages, Quva BrightStream Shortage Navigator | local impact scoring, days on hand, sourcing, communication | centered on facility inventory and shortage response rather than lightweight external respiratory risk | complement first; prove upstream signal value |
| Enterprise planning suites | SAP IBP, Kinaxis | broad demand planning, forecasting, scenario planning, external-signal ingestion | generic and heavier-weight; not purpose-built for respiratory shortage preparedness | do not replace; integrate with or sit beside them later |

## 1. What buyers appear to do today

### Manual shortage management is still cross-system and labor-heavy

ASHP’s shortage-management guidance, as summarized by PSNet, recommends:

- operational assessments
- a dedicated shortage team
- communication with patients and providers

That alone tells us the buyer’s real problem is a workflow problem, not just a
data-visualization problem.

ASHP’s 2024 coverage of UNC Health’s shortage analytics work reinforces the
same point:

- teams ask operational questions like:
  - how long until we run out
  - what alternatives should prescribers use
  - do we need to postpone procedures
- the needed numbers may sit across multiple software systems and formats
- one shortage example required comparing wholesaler purchasing invoices
  against EMR utilization

The Quva BrightStream case study on ASHP makes the fragmentation even more
explicit:

- shortages are often discovered only when wholesaler or supplier orders are
  not fulfilled
- pharmacy information may sit across the EHR, wholesaler purchasing systems,
  ADS platforms, and central pharmacy systems
- those sources are in inconsistent formats
- teams often rely on purchasing history instead of true usage

The practical takeaway is simple:

- the starting point is usually fragmented
- the workflow is already real
- a useful product has to reduce reconciliation and prioritization effort

## 2. Replacement Categories We Need To Position Against

## A. Shortage Data Sources: ASHP and FDA

### What they clearly do

ASHP’s licensed Drug Shortages API is positioned as a cloud-hosted,
daily-updated source of shortage intelligence that integrates into:

- medication management systems
- supply chain optimization solutions
- EHR workflows
- referential drug information resources

ASHP also emphasizes features that buyers clearly value:

- shortage bulletins
- alternative therapy guidance
- active monitoring with manufacturers

### What this means for us

We should not position against ASHP as if it is obsolete.

ASHP is better understood as:

- a trusted upstream shortage data source
- a likely partner or input
- proof that shortage data integration already matters commercially

### Where our wedge remains distinct

ASHP does not by itself equal a respiratory risk product.

Our wedge is still different if we focus on:

- regional respiratory demand pressure
- weather, smoke, and surveillance drivers
- next-week prioritization
- a watchlist that helps a shortage team know where to look first

## B. Facility-Level Shortage Workflow Tools

### Bluesight / CostCheck + Shortages

Bluesight’s public product pages and ASHP-hosted case study show a very clear
workflow:

- combine purchasing trends, historical buying patterns, and current inventory
- calculate remaining days on hand
- cross-reference purchasing and inventory data with FDA and ASHP shortage
  intelligence
- identify equivalent NDCs from wholesalers
- centralize communication and decision tracking

That tells us the product category is real and that buyers value:

- prioritization
- local impact scoring
- market alternatives
- centralized communication

### Quva BrightStream / Shortage Navigator

ASHP’s Quva BrightStream case study shows a similar pattern:

- combine ASHP shortage data, public information, community data, and local
  utilization
- normalize disparate pharmacy data
- surface inventory, usage, days on hand, and incoming supply
- track action plans and communication

The same case study is especially important for our specific wedge because it
explicitly mentions medications affected by:

- seasonality
- spikes in diseases
- pandemics

It also mentions inhalers and nebulizers as examples of medications whose
availability had to be tracked during demand spikes.

### What these products prove

These products are not bad news for us. They are evidence that:

- hospitals will adopt shortage workflow tooling
- the user problem is operational, not academic
- buyers care about prioritization more than raw monitoring

### What they do not remove

Their public positioning is heavily centered on:

- facility-specific inventory
- purchasing history
- days-on-hand calculations
- supplier or wholesaler visibility
- local shortage mitigation workflow

That leaves room for a complementary upstream layer focused on:

- external respiratory demand pressure
- geography-level signal detection
- next-week preparedness
- a fast low-integration pilot that works before a full inventory integration

Important caution:

- the strongest ROI stories in this category are often vendor-authored case
  studies
- use them as directional evidence of buyer expectations, not independent proof
  of average results

## C. Enterprise Planning Suites

### SAP IBP

SAP’s official documentation makes clear that SAP IBP demand sensing is a broad
enterprise planning capability:

- it creates optimized short-term forecasts from consensus demand and recent
  demand signals
- it uses internal inputs such as deliveries, sales orders, promotions, and
  open orders
- it can also incorporate external signals such as retailer POS data,
  competitor sales, market-share changes, and weather
- it requires planning setup, forecast models, and scheduled jobs

### Kinaxis

Kinaxis publicly positions demand planning in a similarly broad way:

- better forecasting and alignment
- collaborative demand planning
- external signals such as weather and social behavior
- order-fulfillment prioritization
- scenario planning and cross-functional coordination

### What this means for our pitch

We should not claim we replace SAP, Kinaxis, or general demand-planning suites.

Those systems already cover:

- broad demand planning
- cross-functional consensus workflows
- generic external-signal ingestion
- inventory and order tradeoff logic

Our credible distinction is narrower:

- healthcare-specific
- respiratory-first
- shortage-workflow-aware
- fast to prove with public data before heavy enterprise integration

## D. Existing Hospital Systems And Wholesaler Portals

The most useful evidence here comes from the shortage-tool case studies.

The ASHP/Bluesight case says:

- EMRs and ADS tools can provide some inventory visibility
- hospitals still need prioritization, market alternatives, decision-making,
  and communication support

The ASHP/Quva case says:

- teams may only detect a shortage after wholesaler orders are rejected
- teams still struggle to see inventory, utilization, shipments, and days on
  hand in one usable view
- shelf inventory may need to be manually counted

That means the objection:

> "We already have Epic / ERP / wholesaler tools"

is only partially true.

They have pieces of the workflow, but not necessarily:

- the integrated shortage view
- the prioritization layer
- the respiratory external-signal view
- the preparedness workflow we are trying to demo

## 3. Best Positioning Statement

The safest one-line positioning is:

> We are not replacing ERP, wholesaler, or shortage-management systems. We are
> adding an upstream respiratory demand-risk and shortage-watch layer that helps
> shortage teams know where to look first next week.

That line does three useful things:

- acknowledges incumbents
- narrows our claim
- preserves room for a future integration story

## 4. Best Judge-Defense Answers

## “Why not just use ASHP?”

Use this:

> ASHP is a trusted shortage data source and could be part of our stack. But it
> tells you about shortage conditions and clinical alternatives. Our wedge is an
> external respiratory risk layer that helps planners and shortage teams see
> where pressure may rise next week and what deserves attention first.

## “Why isn’t this just SAP or Kinaxis?”

Use this:

> SAP and Kinaxis are broad enterprise planning suites. We are a narrow,
> respiratory-first healthcare workflow wedge built around public respiratory
> signals, shortage context, and pharmacy operations use cases.

## “Why wouldn’t a shortage-workflow vendor already do this?”

Use this:

> They may eventually. But their public positioning today is centered on local
> inventory, purchasing, and shortage response. Our fast-entry wedge is earlier
> warning and respiratory-specific prioritization using public signals, which is
> lighter to demo and lighter to pilot.

This last point is an inference from current public positioning, so it should
be presented carefully in conversation.

## “Why hospitals first if bigger players exist?”

Use this:

> Because the hospital shortage workflow is already visible, recurring, and
> measurable. It is easier to prove value there with lighter integration before
> expanding into broader distributor or manufacturer planning stacks.

## 5. Product Implications

This positioning implies several build choices:

- show driver transparency, not just a score
- export a watchlist or action table, not just a dashboard
- keep the first pilot no-PHI or low-PHI if possible
- support a shortage-meeting workflow, not just passive monitoring
- leave room for future ASHP licensing or local inventory integration

It also implies several things we should avoid claiming:

- exact NDC demand forecasting
- replacement of SAP, Kinaxis, ERP, or wholesaler systems
- closed-loop replenishment from public data alone
- complete shortage prevention

## 6. Research Gaps Still Worth Closing

The next evidence gaps are now narrower:

- comparable-product pricing is still not transparent from public sources
- most public ROI evidence in this category is vendor-authored
- buyer interviews should test whether users prefer:
  - an upstream external-signal tool first
  - or an immediate inventory-integrated workflow product

## Sources

- https://www.ashp.org/products-and-services/ashp-licensing/ashp-drug-shortages
- https://www.ashp.org/products-and-services/ashp-licensing/ashp-drug-shortages/costcheck-case-study
- https://www.ashp.org/products-and-services/ashp-licensing/ashp-drug-shortages/quva-brightstream-case-study
- https://psnet.ahrq.gov/issue/ashp-guidelines-managing-drug-product-shortages
- https://news.ashp.org/News/MeetingNews/2024/12/11/dont-overthink-the-data-for-drug-shortage-management
- https://bluesight.com/drug-purchasing-optimization/shortages/
- https://bluesight.com/drug-purchasing-optimization/
- https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/feae3cea3cc549aaa9d9de7d363a83e6/26578154c2652357e10000000a44176d.html
- https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/09154e4f345c46edb1d74f782be4d9bd/c4143c55a5ef9a2de10000000a174cb4.html
- https://www.kinaxis.com/en/solutions/demand-planning?language=en
- https://www.kinaxis.com/en/demand-planning-faqs
