# Biopharma Demand Forecasting

Hackathon MVP for **localized shortage early warning for respiratory meds**.
The current repo ships a demo-ready skeleton with:

- deterministic sample data for all 50 states
- local CSV loaders for real hackathon inputs
- browser-upload CSV support for hosted demos
- a transparent risk-scoring pipeline
- a Streamlit dashboard entrypoint
- an operations-planner workflow with recommended actions and buffer allocation
- a small terminal snapshot command for smoke testing

## Product framing

Keep the story narrow and believable:

> We forecast where respiratory medication demand risk is likely to rise next
> week so planners can pre-position attention before local supply strain shows
> up.

This repo intentionally forecasts a **risk index**, not exact production units
or literal confirmed shortages.

## What is implemented

### Core pipeline

- `src/biopharma_forecast/demo_data.py`
  - generates stable synthetic state-week respiratory, weather, and air-quality
    signals
- `src/biopharma_forecast/data_loaders.py`
  - loads `data/local/*.csv` or browser-uploaded CSVs when you have real hackathon data
- `src/biopharma_forecast/pipeline.py`
  - scores each state into a next-week demand-risk band with driver
    contributions
- `src/biopharma_forecast/ops_planner.py`
  - converts the forecast into a watchlist, action pack, and allocation plan
- `src/biopharma_forecast/cli.py`
  - prints a hotspot ranking in the terminal
- `src/biopharma_forecast/app.py`
  - powers the Streamlit dashboard

### App entrypoints

- `forecast_snapshot.py`
  - convenience script for a terminal forecast snapshot
- `streamlit_app.py`
  - convenience script for `streamlit run`

## Quick start

### 1. Smoke test the MVP in the terminal

```bash
python3 forecast_snapshot.py --mode demo --top 8
```

### 2. Export starter CSVs you can edit

```bash
python3 forecast_snapshot.py --seed-local-bundle data/local
```

That creates:

- `data/local/state_profiles.csv`
- `data/local/weekly_signals.csv`
- `data/local/shortage_watch.csv`

### 3. Build a CDC and weather-backed local bundle

This fetches live CDC NREVSS state-level respiratory data, then layers in live
National Weather Service forecast features for representative state locations,
writing the result into the same CSV contract used by the app:

```bash
python3 forecast_snapshot.py --build-cdc-bundle data/local
```

Extra outputs:

- `data/local/cdc_nrevss_state_pathogen.csv`
- `data/local/cdc_bundle_summary.json`
- `data/local/nws_forecast_state_weather.csv`

### 4. Run the Streamlit dashboard

Create a local virtual environment and install the demo dependency:

```bash
python3 -m venv .venv
./.venv/bin/pip install '.[demo]'
```

Then run:

```bash
./.venv/bin/streamlit run streamlit_app.py
```

Hosted demo tip:

- In the deployed app, switch `Data mode` to `upload` if you want to drag in a
  fresh CSV bundle from your laptop instead of relying on server-side files.

## Deploy Today

### Fastest option: Streamlit Community Cloud

This repo is now set up for a fast Streamlit deploy:

- `streamlit_app.py` is the web entrypoint
- `requirements.txt` pins the Streamlit dependency
- `data/local/` already contains a committed demoable bundle, so the app can
  boot without a live data fetch

Recommended steps:

1. Push this repo to GitHub.
2. Go to Streamlit Community Cloud and create a new app.
3. Select your repo and branch.
4. Set the main file path to `streamlit_app.py`.
5. Deploy.

### Fallback option: Docker host

If you hit GitHub or Community Cloud friction, this repo also includes a
`Dockerfile`, so you can deploy it to any Docker-friendly host.

Local smoke test:

```bash
docker build -t respiratory-risk-mvp .
docker run -p 8501:8501 respiratory-risk-mvp
```

Then open `http://localhost:8501`.

## Local data contract

See `data/local/README.md` for the CSV schema.

Required:

- `state_profiles.csv`
- `weekly_signals.csv`

Optional:

- `shortage_watch.csv`

## Recommended demo flow

1. Show the national hotspot ranking.
2. Highlight the top 3 states for next week.
3. Drill into one state and explain the top drivers.
4. Open the planner workflow and show the action pack plus buffer allocation.
5. Download the CSV or exec brief as if handing it to an ops team.
6. Show the shortage overlay as urgency context.
7. Move the scenario sliders to simulate smoke, heat, or respiratory surge.

## Repo layout

- `docs/research_brief.md` - framing, risks, and positioning
- `docs/data_sources.md` - public datasets and access patterns
- `docs/mvp_plan.md` - fastest path to a working demo
- `data/local/README.md` - CSV contract for real inputs
- `src/biopharma_forecast/` - code for loaders, scoring, and app logic

## Notes

- Demo mode uses synthetic data so the app works immediately.
- `--build-cdc-bundle` makes `respiratory_activity_index` and
  `respiratory_trend_index` CDC-backed and adds a live NWS-backed latest row for
  the weather fields.
- The shortage overlay is synthetic in demo mode unless you provide your own
  `shortage_watch.csv`.
- Python package metadata now targets Python `>=3.9` so it matches common
  laptop environments more easily during the hackathon.
