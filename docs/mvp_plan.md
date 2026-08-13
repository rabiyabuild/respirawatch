# MVP Plan

## Goal

Build a demo that forecasts **next-week respiratory medication demand risk by
state**.

## Scope lock

Keep these fixed unless we learn something critical:

- geography: state
- cadence: weekly
- medication class: respiratory
- audience: planners or distributors
- output: demand risk index, not exact unit volume

## Architecture

### Data layer

- raw files or API pulls saved by source
- one cleaned feature table
- one modeling table at `state x week x medication_class`

### Modeling layer

- seasonal naive baseline
- simple linear baseline
- tree-based model
- lightweight evaluation script

### App layer

- US map or ranked state table
- trend chart for one selected state
- feature-driver explanation
- optional shortage overlay

## Minimal data recipe

If time is tight, use only:

1. CDC respiratory activity
2. NOAA historical weather
3. Census population features

That is enough for a credible prototype.

## Better data recipe

Add:

4. EPA AQI / PM2.5
5. CMS baseline prescription utilization

That gives the commercial story more weight.

## Fastest build order

1. Create a state-week index.
2. Load CDC weekly respiratory data as the target proxy.
3. Aggregate weather to the same week-state grain.
4. Join Census normalization features.
5. Add AQI if possible.
6. Train baseline models.
7. Build a single compelling dashboard view.

## Modeling recommendation

### Baseline

Predict this week from recent history and seasonality.

Examples:

- last-week carry forward
- same-week-last-year if enough history exists

### Stronger model

Use XGBoost or random forest with:

- lagged respiratory activity
- weather summaries
- air quality summaries
- week-of-year seasonality
- population context

### Evaluation

For hackathon purposes, track:

- MAE or RMSE
- directional accuracy on rising-risk weeks
- top-k hotspot precision if you rank states

## Demo design

A good 90-second demo:

1. Show the US map or state ranking.
2. Highlight three states with elevated next-week risk.
3. Drill into one state and show the trend plus drivers.
4. Explain the operational action:
   shift inventory, pre-position stock, or increase distributor attention.

## 6-hour path

1. Build one state-week table.
2. Use CDC as target proxy.
3. Join NOAA + Census.
4. Train one baseline and one tree model.
5. Show next-week hotspots.

## 12-hour path

Add:

- EPA air quality
- CMS utilization baseline
- shortage overlay
- scenario mode using forecast weather or smoke events

## Next step after the demo

If the demo resonates and we want to move toward a real shortage-operations
pilot, the next build step should not be a more complex forecast model.

It should be a lightweight operational data contract and workflow layer.

Recommended additions:

- `inventory_positions.csv`
- `incoming_supply.csv`
- `consumption_history.csv`
- `substitution_rules.csv`
- `action_plans.csv`

That would let the product answer:

- where local inventory actually sits
- what the real runway is
- what supply is still expected
- which mitigation actions are already in progress

See `docs/user_workflow_and_build_requirements_brief.md` for the user-workflow
reasoning behind this sequence.

## Suggested AWS stack

- Amazon S3 for raw and cleaned data
- AWS Glue Data Catalog for tables
- Amazon Athena for SQL exploration
- SageMaker notebook or plain Python for modeling
- Streamlit for the demo app

## Deliverables judges can understand fast

- one-sentence problem statement
- one architecture diagram
- one map or ranked table
- one example forecast
- one action recommendation

## Crisp pitch line

"We forecast where respiratory medication demand risk is likely to rise next
week by combining weather, air quality, and respiratory surveillance signals."
