# Research Brief

## Executive take

This is a strong hackathon idea if we frame it as **regional demand risk
forecasting for weather-sensitive drug classes** instead of end-to-end pharma
manufacturing optimization.

That smaller framing is more credible because:

- weather affects some disease patterns and symptom burden
- demand is highly regional
- useful public aggregate data exists
- we can avoid regulated patient-level data

## Best wedge

The cleanest first use cases are:

1. asthma and COPD rescue medication demand risk
2. allergy medication demand risk
3. antiviral demand risk during flu or RSV waves

These are much more defensible than trying to forecast oncology, rare disease,
or broad chronic medication demand from weather alone.

## Strongest story for judges

"We are not trying to tell big pharma the exact number of units to manufacture.
We are building an external-demand signal that helps planners identify where
respiratory medication demand risk is likely to rise next week."

That keeps the story:

- focused
- believable
- useful
- demo-friendly

## Product concept

### Inputs

- short-term and historical weather
- geography
- air quality
- seasonality
- respiratory surveillance
- baseline medication utilization

### Outputs

- predicted demand index by state or region
- top drivers behind the forecast
- early warning flags for likely surges

### End users

- pharma demand planners
- distributors
- regional supply teams
- health systems
- public health agencies

## Why scraping should not be the starting point

For the MVP, use official APIs and bulk downloads first. Scraping should be a
last resort.

Why:

- APIs are faster to defend in a demo
- structured files are easier to refresh
- scraping adds fragility and legal ambiguity
- the highest-value inputs already exist in machine-readable form

## What "demand forecasting" should mean here

For a hackathon MVP, demand forecasting should mean one of these:

### Option A: Demand risk index

Forecast a normalized risk score for a medication class by state-week.

Best for:

- speed
- interpretability
- easier judge explanation

### Option B: Proxy-demand forecasting

Use weekly respiratory surveillance as the target and explain it as a proxy for
likely medication demand.

Best for:

- respiratory meds
- antivirals
- limited time

### Option C: Historical utilization baseline plus short-term uplift

Use annual or slower-moving prescription utilization as a baseline and let
weather, air quality, and surveillance explain near-term uplift.

Best for:

- stronger commercial story
- better geographic grounding

## Recommended MVP

### Problem

Predict next-week respiratory medication demand risk by state.

### Target

A normalized demand risk score for a respiratory medication class.

### Features

- temperature
- humidity
- precipitation
- AQI and PM2.5
- respiratory activity intensity
- population and age mix
- week of year
- lagged target values

### Model sequence

Start simple:

1. seasonal naive baseline
2. linear regression
3. XGBoost or random forest

If the tree model beats the baseline and the story is clear, stop there.

## Geography choice

State-level is the safest first cut.

Why:

- easier public data alignment
- simpler joins
- fewer missing-data problems
- cleaner demo narrative

County-level is visually appealing but materially harder to assemble quickly.

## Success metrics

For a hackathon, success is not perfect accuracy. Success is showing:

- plausible signal
- interpretable drivers
- a believable operational action
- a credible path to production data

## Risks and weak points

Main challenge:

- direct pharmacy demand data is hard to obtain in real time

Other risks:

- weather is only one demand driver
- payer and prescribing behavior can dominate signal
- supply constraints can distort observed utilization
- CMS data is useful but not real-time
- some surveillance data is regional instead of state-level

## Mitigations

- keep the claim at "risk forecasting," not exact unit planning
- anchor on one medication class
- use lag features and seasonality baselines
- label any synthetic target clearly
- add shortage data as a consequence layer, not the target

## Recommended backlog order

1. Build a state-week table using CDC + NOAA/NWS + Census.
2. Add EPA AQI and PM2.5.
3. Add CMS drug-utilization baseline.
4. Add FDA shortage overlay.
5. Add scenario mode using forecast weather or smoke events.

## If we have extra time

- compare state versus HHS-region models
- add feature attribution with SHAP
- build a "what if wildfire smoke spikes?" scenario panel
- overlay current shortage status for high-risk drugs
