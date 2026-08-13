# Implementation Readiness And Hospital Pilot Playbook

Last updated: 2026-08-13

## Bottom Line

The fastest path to a **real** first hospital pilot is not a deeply embedded
clinical app.

It is a **hospital pharmacy operations workflow product** that:

- avoids patient-level PHI if possible
- does not require EHR embedding on day 1
- ingests a small set of operational files or feeds
- supports a recurring shortage-review workflow
- shows one measurable KPI before asking for heavier integrations

Public evidence does not prove that every health system approves vendors the
same way.

But it does prove something important:

> hospital pilots usually require third-party intake, security review,
> contracting, and often additional operational requirements before a vendor is
> fully approved.

That means product strategy and deployment strategy have to be designed
together.

## What We Can Defend

## 1. PHI is the most important scope boundary

HHS defines protected health information as **individually identifiable health
information** held or transmitted by a covered entity or its business
associate.

HHS also says:

- de-identified information is no longer considered PHI
- a business associate is generally a party acting on behalf of a covered
  entity that creates, receives, maintains, or transmits PHI
- a BAA is required when a covered entity uses a business associate for PHI
- a cloud provider that stores only de-identified information is not a business
  associate
- a cloud provider that stores encrypted ePHI is still a business associate

This does **not** mean we can casually call any data set "non-PHI."

It means the first pilot should be designed to avoid patient-level identifiable
data unless the KPI truly requires it.

## 2. "Just remove names" is not a sufficient de-identification strategy

If we later use patient-level data and try to de-identify it, HHS guidance is
clear that Safe Harbor requires the removal of much more than names.

Examples include:

- all geographic subdivisions smaller than a state in many cases
- all date elements directly related to an individual except year
- medical record numbers
- account numbers
- full-face photos
- any other unique identifying code

So the easiest pilot is usually not "take PHI and lightly scrub it."

It is:

- do not ingest patient-level records yet
- use operational inventory, ordering, and aggregate utilization data first

## 3. Public health-system sources show vendor review is a real gating step

Publicly available health-system and academic medical center materials show a
consistent pattern.

- Penn Medicine says all initiatives involving third parties must be entered
  into its third-party management system, after which TPRM evaluates the
  request and provides results to procurement contacts.
- UMass Chan says security review can require a vendor SOC 2 Type 2 report or
  other third-party attestation, the hosting provider's attestation, a vendor
  security questionnaire, and proposed contract documents including a BAA or
  data management agreement if applicable.
- UCLA says a third-party request can take **up to nine weeks** for triage,
  assessment, and contract review.
- Kaiser Permanente publicly lists supplier terms, insurance requirements, AI
  requirements, BAA requirements, business continuity requirements, computer
  system access requirements, and data security requirements.
- Providence publicly describes a supplier credentialing program that handles
  background, compliance, and sanction-screening requirements for site access.

These materials are institution-specific, not universal law.

But together they strongly support a practical conclusion:

> even a useful pilot can stall if we treat security, contracting, and data
> review as afterthoughts.

## 4. EHR integration is possible, but it is not the fastest starting point

HL7's current SMART App Launch implementation guide is based on **FHIR R4** and
defines patterns for third-party apps to authorize and integrate with
FHIR-based systems.

It also makes several practical realities clear:

- SMART apps can launch inside or outside an EHR workflow
- app registration with the EHR is a one-time setup step that can happen
  out-of-band
- SMART handles authorization and launch patterns, but core HIPAA controls such
  as end-user authentication, session timeout, security auditing, and
  accounting of disclosures are outside the scope of the profile

So SMART on FHIR is a strong later integration path, but not a magic shortcut
that removes product security work.

## 5. Inventory interoperability is still immature

FHIR has supply-related resources, but the specific inventory resources remain
early.

- `InventoryReport` in FHIR R5 is maturity level 0 and Trial Use
- `InventoryItem` in FHIR R5 is maturity level 0 and Draft

That supports a key implementation choice:

> we should not make standards-based inventory interoperability a prerequisite
> for the first pilot

The first pilot should assume operational supply data will arrive through:

- scheduled CSV extracts
- wholesaler files or APIs
- ERP or purchasing exports
- ADC or warehouse reports

## 6. If PHI becomes necessary later, AWS already has a credible path

AWS HealthLake documentation says:

- HealthLake is HIPAA eligible
- it uses the FHIR R4 specification
- if PHI is stored on AWS through HealthLake, a BAA is required

That means AWS can support a later PHI-capable architecture.

It does **not** mean we should introduce HealthLake or PHI on day 1 if the
first pilot can win without them.

## Product Strategy Implications

## Recommended lane A: fast-approval hospital operations pilot

This should be the default first real product.

### Scope

- no patient-level records
- no in-chart EHR launch requirement
- no DSCSA traceability requirement
- one medication watchlist domain, such as respiratory therapies

### Data inputs

- public respiratory and environmental signals
- shortage watch data
- inventory on hand
- open orders and wholesaler status
- expected receipts
- aggregate dispense, issue, or usage trends
- approved substitute or conservation notes

### Workflow

- weekly shortage-review view
- prioritized watchlist
- runway estimate
- action list
- exportable summary for shortage meetings

### Why it is commercially easier

- fewer approval surfaces
- lighter privacy review
- less integration complexity
- faster time to show value

Important note:

This lane may reduce or avoid HIPAA business-associate scope **if** the actual
fields do not contain individually identifiable health information.

That determination still needs customer review.

## Recommended lane B: PHI or EHR-integrated clinical pilot

This is a valid later path, not the best first path.

### What it adds

- patient-level medication data
- SMART on FHIR or in-EHR launch
- stronger clinical decision support ambitions
- deeper permissioning and audit needs

### What it triggers

- BAA execution
- HIPAA-ready hosting and controls
- more security review
- app registration with EHR authorization services
- likely longer implementation timelines

### When it becomes worth it

- when the buyer explicitly needs patient-level workflow impact
- when facility-level or aggregate runway is not enough
- when provider-facing guidance is the key commercial value

## Minimum Enterprise Readiness Packet

Before approaching a serious hospital pilot, we should be able to hand over a
compact package with:

- one-page system architecture and data-flow diagram
- exact field-level data inventory
- PHI classification by field
- hosting and subprocessor list
- encryption in transit and at rest
- identity and access model
- audit-log approach
- retention and deletion policy
- incident response contact path
- business continuity and backup approach
- sample Statement of Work and contract language
- BAA or data-management addendum if applicable
- security questionnaire response set
- security attestation if available

This list is partly inference, but it is strongly supported by the public
health-system materials above.

## First 90-Day Pilot Motion

This is the strongest practical sequence for a first real pilot.

## Weeks 0-2: scope and intake

- confirm sponsor in pharmacy operations
- choose one shortage workflow and one KPI
- define exact data fields
- determine whether any field introduces PHI
- start third-party intake immediately

Reason:

Public TPRM material from UCLA and Penn shows approval work can run in parallel
with product setup and should not wait until the end.

## Weeks 2-4: data contract and security packet

- obtain sample files or exports
- map medication identifiers
- finalize security packet
- answer vendor questionnaire
- provide draft SOW and any required addenda

## Weeks 4-6: working pilot setup

- ingest data on a repeatable schedule
- validate watchlist output with the buyer
- baseline current shortage-review time and process
- calibrate thresholds for watch, elevated, and act-now states

## Weeks 6-10: live operational use

- run with the buyer's weekly shortage cadence
- collect action examples
- measure time saved and earlier intervention signals
- document missed cases and false positives

## Weeks 10-12: pilot readout

- compare to baseline KPI
- capture user feedback
- decide whether to add deeper integration
- decide whether to broaden beyond respiratory therapies

## What We Should Build First

The first serious product should emphasize:

- medication normalization
- ingest adapters for CSV, SFTP, or simple APIs
- shortage watchlists
- facility or region relevance scoring
- runway and receipt visibility
- action-plan notes
- exports and recurring review summaries
- auditability and basic admin controls

## What We Should Not Make Mandatory For Pilot 1

Avoid requiring these before the first paid proof point:

- in-chart EHR embedding
- patient-level PHI ingestion
- FHIR inventory interoperability
- custom real-time integrations everywhere
- package-level DSCSA workflows
- broad multi-therapeutic scope
- advanced generative-AI features without workflow value

## Hardest Risks To Manage Early

The biggest execution risks now appear to be:

- accidentally pulling PHI into a pilot that did not need it
- underestimating TPRM and contracting time
- requiring too much integration before value is proven
- selling a dashboard instead of a shortage-operations workflow
- skipping security artifacts until late in the process

## Most Important Practical Conclusion

If we want a product that can actually get adopted, the first version should be
designed as:

> a low-governance, no-or-low-PHI shortage-operations layer for hospital
> pharmacy teams, with public signals plus a small operational data contract,
> not as a fully embedded clinical application on day one

That is the strongest path to:

- a real pilot
- a short proof cycle
- defensible ROI
- a product that can later expand into deeper clinical or upstream supply-chain
  workflows

## Sources

- [HHS Business Associates guidance](https://www.hhs.gov/hipaa/for-professionals/privacy/guidance/business-associates/index.html)
- [HHS de-identification guidance](https://www.hhs.gov/hipaa/for-professionals/special-topics/de-identification/index.html)
- [HHS FAQ on de-identified data and CSPs](https://www.hhs.gov/hipaa/for-professionals/faq/2085/if-a-csp-receives-and-maintains-only-information-that-has-been-de-identified-in-accordance-with-the-hipaa-privacy-rule-is-it-is-a-business-associate/index.html)
- [HHS FAQ on encrypted ePHI and business associates](https://www.hhs.gov/hipaa/for-professionals/faq/2076/if-a-csp-stores-only-encrypted-ephi-and-does-not-have-a-decryption-key-is-it-a-hipaa-business-associate/index.html)
- [AWS HealthLake overview](https://docs.aws.amazon.com/healthlake/latest/devguide/what-is.html)
- [AWS HealthLake FAQs](https://aws.amazon.com/healthlake/faqs/)
- [HL7 SMART App Launch overview](https://hl7.org/fhir/smart-app-launch/)
- [HL7 SMART App Launch authorization flow](https://www.hl7.org/fhir/smart-app-launch/STU2.1/app-launch.html)
- [HL7 FHIR InventoryReport](https://fhir.hl7.org/fhir/inventoryreport.html)
- [HL7 FHIR InventoryItem](https://fhir.hl7.org/fhir/inventoryitem.html)
- [Penn Medicine TPRM program](https://www.med.upenn.edu/pmacs/penn-medicine-third-party-risk-management-program)
- [UMass Chan vendor security assessment requirements](https://www.umassmed.edu/it/security/information-security-assessments/)
- [Kaiser Permanente vendor contract requirements](https://supplier.kp.org/formsreqs/)
- [UCLA third-party risk management FAQ](https://ociso.ucla.edu/services/third-party-risk-management/faqs)
- [Providence supplier credentialing and access](https://www.providence.org/business/supplier-information/site-access)
- [Columbia University business associate agreement policy](https://universitypolicies.columbia.edu/content/business-associate-agreement)
