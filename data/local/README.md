# Local Data Contract

Drop real hackathon CSVs into this folder to replace the synthetic demo data.

Required files:

- `state_profiles.csv`
- `weekly_signals.csv`

Optional file:

- `shortage_watch.csv`

## `state_profiles.csv`

Required columns:

- `state_code`
- `state_name`
- `region`
- `size_scale`
- `vulnerability_index`
- `baseline_rx_index`

Example meaning:

- `size_scale`: relative state demand size from `0.0` to `1.0`
- `vulnerability_index`: relative respiratory vulnerability on a `0` to `100` scale
- `baseline_rx_index`: baseline respiratory medication utilization on a `0` to `100` scale

## `weekly_signals.csv`

Required columns:

- `week_end`
- `state_code`
- `respiratory_activity_index`
- `respiratory_trend_index`
- `forecast_temperature_stress`
- `forecast_air_quality_stress`
- `current_aqi`
- `current_pm25`
- `temperature_anomaly_f`
- `humidity_pct`
- `precipitation_index`

Notes:

- `week_end` should be an ISO date like `2026-08-15`
- scores can stay on `0` to `100` scales where possible
- `respiratory_trend_index` is allowed to be negative

## `shortage_watch.csv`

Required columns:

- `generic_name`
- `product_label`
- `status`
- `severity`
- `notes`

Notes:

- `severity` should be a small integer like `1` to `5`
- rows with `status` values like `resolved`, `closed`, or `cleared` are ignored by the scoring layer

## Quick bootstrap

To export a starter bundle that matches this contract:

```bash
python3 forecast_snapshot.py --seed-local-bundle data/local
```

To populate the respiratory columns from live CDC NREVSS data:

```bash
python3 forecast_snapshot.py --build-cdc-bundle data/local
```

That command now also writes a live `nws_forecast_state_weather.csv` file and
uses it to populate the latest row in `weekly_signals.csv`.
