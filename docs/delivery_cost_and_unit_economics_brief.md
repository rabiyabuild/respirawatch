# Delivery Cost And Unit Economics Brief

Last updated: 2026-08-13

## Bottom Line

The strongest unit-economics insight so far is:

> for a lean, no-PHI hospital pilot, cloud infrastructure is likely **not** the
> main cost problem

The main cost problem is:

- implementation labor
- security and procurement work
- custom data-contract setup
- customer-specific workflow configuration

That matters because it changes how we should build and price the product.

If we keep the first pilot:

- no-PHI or low-PHI
- low-integration
- batch-oriented
- focused on one shortage workflow

then the direct AWS bill can stay relatively modest.

If we allow:

- custom integrations everywhere
- EHR embedding too early
- PHI-capable architecture too early
- heavy BI tooling before needed

then delivery costs rise much faster from labor and governance than from core
compute.

## What The Official Pricing Evidence Suggests

## 1. A small Streamlit-style app can be inexpensive to host

AWS App Runner pricing in common U.S. regions lists:

- **$0.064 per vCPU-hour** for active container compute
- **$0.007 per GB-hour** for memory

AWS's own App Runner examples for a **1 vCPU / 2 GB** service show:

- a development or test app paused most of the day at about **$4.80/month**
- a lightweight, latency-sensitive app at about **$25.50/month**
- a busier production-style app at about **$102/month**

Those are AWS examples, not our exact workload.

But they strongly suggest the current repo's front-end serving layer does not
need expensive baseline infrastructure.

## 2. Light batch ETL is also cheap at small scale

AWS Glue pricing examples show:

- a **6 DPU** Spark ETL job running for **15 minutes** costs **$0.66**
- Glue Data Catalog storage and access include the first **1 million** objects
  and first **1 million** accesses for free

If a daily ETL job looked roughly like AWS's own example, it would imply about
**$19.80/month** for that job alone.

That means recurring batch refreshes are economically easy for an early pilot,
as long as we keep the pipeline simple.

## 3. Scheduling is effectively free at pilot scale

Amazon EventBridge Scheduler includes **14 million invocations per month** in
the free tier, and then **$1.00 per million** scheduled invocations after that.

For a daily or hourly pipeline scheduler, that is essentially negligible in the
early stages.

## 4. Query cost is manageable if we store data correctly

Amazon Athena pricing examples show:

- scanning **3 TB** of uncompressed text would cost **$15**
- compressing that same data to **1 TB** drops the query to **$5**
- storing it in a columnar format like Parquet and reading only one quarter of
  the data drops the example to **$1.25**

This is less a warning about Athena than a warning about sloppy data layout.

For our product, good storage format and partitioning are part of the business
model, not just engineering hygiene.

## 5. S3 is not the cost bottleneck for the MVP

Amazon S3 pricing says it is pay-as-you-go and has **no minimum charge**.

That does not mean storage is free.

It means an early pilot with modest data volume is unlikely to be constrained by
raw object-storage cost before it is constrained by labor or workflow friction.

## 6. BI seat pricing can matter more than core storage

If we move from Streamlit to managed BI sharing, Amazon Quick pricing shows:

- **Reader** pricing starts at **$3/user/month**
- **Author** pricing is **$24/user/month**
- **Author Pro** is **$40/user/month**
- accounts with at least one Pro user, or with Q&A/Topics enabled, can trigger
  a **$250/month** infrastructure fee

That means a simple author-plus-readers analytics setup can be inexpensive, but
turning on higher-end BI features too early can create a noticeable step-up in
monthly cost.

## 7. PHI-capable FHIR storage introduces a real always-on cost floor

AWS HealthLake pricing says the data store is:

- **always running**
- **charged by the hour**
- priced at **$0.27 per Data Store hour**

A simple monthly equivalent for a 30-day month is about **$194.40/month** for
one always-on data store, before other surrounding service costs.

That is still not catastrophic.

But it is a meaningful cost floor compared with a lean non-PHI signal product,
and it reinforces the idea that we should avoid the PHI lane until the buyer
really needs it.

## Directional Cost Scenarios

These are not exact production budgets.

They are directional scenarios built from the official AWS examples above.

## Scenario A: very lean demo or internal pilot

Assumptions:

- App Runner front end roughly like AWS's development/test example
- one daily ETL job roughly like AWS Glue's 15-minute / 6 DPU example

Directional monthly cost:

- App Runner: **$4.80/month**
- Daily Glue ETL: **$19.80/month**
- Combined directional subtotal: about **$24.60/month**

Excluded here:

- S3 requests and storage
- Athena query spend
- logs and monitoring
- support labor

## Scenario B: business-hours operational pilot

Assumptions:

- App Runner front end roughly like AWS's lightweight, always-warm example
- one daily ETL job roughly like the same Glue example

Directional monthly cost:

- App Runner: **$25.50/month**
- Daily Glue ETL: **$19.80/month**
- Combined directional subtotal: about **$45.30/month**

This is probably the most useful mental model for a first real low-volume
pilot.

## Scenario C: busier but still modest pilot

Assumptions:

- App Runner front end roughly like AWS's higher-traffic example
- same daily ETL example

Directional monthly cost:

- App Runner: **$102/month**
- Daily Glue ETL: **$19.80/month**
- Combined directional subtotal: about **$121.80/month**

Again, this excludes storage, queries, logs, and people.

## Scenario D: PHI / FHIR lane uplift

If we add one always-on HealthLake data store:

- HealthLake baseline: about **$194.40/month**

That means the PHI lane can add a baseline service cost that is several times
the lean non-PHI app-hosting cost even before we count the labor and compliance
work around it.

## Scenario E: managed BI seat uplift

If we choose Quick instead of Streamlit for a small internal deployment:

- 1 Author + 2 Readers is about **$30/month**

If we instead enable Pro-tier authoring with the per-account infrastructure
fee:

- 1 Author Pro + 2 Readers + infrastructure fee is about **$296/month**

That is not huge in enterprise terms, but it is large relative to the lean app
hosting path.

## Human Labor Dominates Early COGS

This is the most important economic insight in the document.

BLS reports:

- median annual wage for software developers of **$133,080** in May 2024
- median annual wage for information security analysts of **$124,910** in May
  2024

That works out to about:

- **$63.98/hour** for a software developer before benefits
- **$60.05/hour** for an information security analyst before benefits

Using purely illustrative staffing assumptions:

- **40 developer hours** is about **$2,559** before benefits
- **8 security analyst hours** is about **$480** before benefits

Together, that is about **67x** the directional **$45.30/month** business-hours
infrastructure scenario above.

This is **not** a claim that every pilot always takes exactly 40 engineering
hours and 8 security hours.

It is a directional demonstration that:

> in the early product, people time can dominate cloud spend by a very large
> margin

## What This Means For Product Design

## 1. Standardization matters more than raw AWS efficiency

The early business does not win or lose on saving a few dollars of compute.

It wins or loses on whether we can standardize:

- one shortage workflow
- one data contract
- one onboarding packet
- one KPI framework

If we standardize those well, gross margins can improve quickly.

If every pilot becomes a custom integration project, we become a services
business with software attached.

## 2. No-PHI design is an economic decision, not just a compliance decision

Avoiding PHI early does not just reduce legal complexity.

It can also:

- avoid an always-on FHIR store too early
- reduce security review burden
- reduce custom EHR integration work
- shorten implementation time

That makes no-PHI design a margin strategy.

## 3. File-based and batch-based pilots are commercially rational

The research so far keeps pointing to the same product shape:

- scheduled files or simple APIs
- daily or weekly refresh
- shortage meeting workflow
- exportable outputs

That is not a compromise because we lack ambition.

It is the economically rational way to prove value before spending margin on
deeper integration.

## 4. Pricing should be anchored to customer ROI and delivery effort, not to raw cloud cost

The cloud bill for a lean pilot can be tiny relative to the buyer's shortage
labor burden and tiny relative to our own onboarding labor.

That means pricing should be driven mainly by:

- buyer ROI
- implementation effort
- support expectations
- integration scope

not by a cost-plus view of AWS spend.

## 5. The biggest early unit-economics risk is custom work

The biggest threats to margin now are:

- custom per-customer integration logic
- custom security questionnaire churn
- bespoke workflow requests before product fit
- deep EHR requests too early
- broad therapeutic expansion before one playbook is repeatable

## Most Important Business Conclusion

The product becomes economically attractive fastest if we build it as:

> a standardized, low-integration, no-or-low-PHI shortage-operations layer
> whose first pilots are cheap to host and expensive only when we let custom
> work creep in

That is the path most likely to produce:

- healthy pilot margins
- short implementation cycles
- a repeatable onboarding motion
- better expansion economics later

## Sources

- [AWS App Runner pricing](https://aws.amazon.com/apprunner/pricing/)
- [AWS Glue pricing](https://aws.amazon.com/glue/pricing/)
- [Amazon Athena pricing](https://aws.amazon.com/athena/pricing/)
- [Amazon S3 pricing](https://aws.amazon.com/s3/pricing/)
- [Amazon EventBridge pricing](https://aws.amazon.com/eventbridge/pricing/)
- [Amazon QuickSight pricing](https://aws.amazon.com/quick/quicksight/pricing/)
- [AWS HealthLake pricing](https://aws.amazon.com/healthlake/pricing/)
- [BLS Occupational Outlook Handbook for software developers](https://www.bls.gov/ooh/computer-and-information-technology/software-developers.htm)
- [BLS Occupational Outlook Handbook for information security analysts](https://www.bls.gov/ooh/computer-and-information-technology/information-security-analysts.htm)
