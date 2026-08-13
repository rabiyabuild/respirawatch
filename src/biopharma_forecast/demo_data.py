"""Deterministic demo data generation for the respiratory-risk MVP."""

from __future__ import annotations

import csv
import math
import random
from datetime import date, timedelta
from pathlib import Path

from .constants import (
    DEFAULT_LOOKBACK_WEEKS,
    DEMO_SHORTAGE_WATCH,
    EARLY_RESP_SURGE_STATES,
    HEAT_PRONE_STATES,
    HUMIDITY_PRONE_STATES,
    SMOKE_PRONE_STATES,
    STATE_CATALOG,
)
from .models import ForecastDataset, ShortageWatchItem, StateProfile, WeeklyStateSignal


def clamp(value: float, lower: float, upper: float) -> float:
    """Constrains a value to an inclusive range."""

    return max(lower, min(upper, value))


def latest_saturday(anchor_date: date | None = None) -> date:
    """Returns the latest Saturday on or before the anchor date."""

    today = anchor_date or date.today()
    days_since_saturday = (today.weekday() - 5) % 7
    return today - timedelta(days=days_since_saturday)


def default_state_profiles() -> tuple[StateProfile, ...]:
    """Builds the default state profile catalog for the demo."""

    return tuple(
        StateProfile(
            state_code=state_code,
            state_name=state_name,
            region=region,
            size_scale=size_scale,
            vulnerability_index=vulnerability_index,
            baseline_rx_index=baseline_rx_index,
        )
        for state_code, state_name, region, size_scale, vulnerability_index, baseline_rx_index
        in STATE_CATALOG
    )


def _demo_shortage_watch() -> tuple[ShortageWatchItem, ...]:
    return tuple(
        ShortageWatchItem(
            generic_name=generic_name,
            product_label=product_label,
            status=status,
            severity=severity,
            notes=notes,
        )
        for generic_name, product_label, status, severity, notes in DEMO_SHORTAGE_WATCH
    )


def _region_phase(region: str) -> float:
    return {
        "West": 0.4,
        "South": 0.9,
        "Midwest": 1.7,
        "Northeast": 2.2,
    }.get(region, 1.0)


def _noise(state_code: str, week_index: int, salt: int) -> float:
    seed = (sum(ord(char) for char in state_code) * 1009) + (week_index * 131) + salt
    return random.Random(seed).uniform(-1.0, 1.0)


def build_demo_dataset(
    lookback_weeks: int = DEFAULT_LOOKBACK_WEEKS,
    anchor_date: date | None = None,
) -> ForecastDataset:
    """Builds a synthetic but stable dataset for the dashboard demo."""

    profiles = default_state_profiles()
    shortage_watch = _demo_shortage_watch()
    last_week = latest_saturday(anchor_date)
    start_week = last_week - timedelta(days=7 * (lookback_weeks - 1))
    weeks = tuple(start_week + timedelta(days=7 * offset) for offset in range(lookback_weeks))

    weekly_signals: list[WeeklyStateSignal] = []
    previous_activity_by_state: dict[str, float] = {}

    for week_index, week_end in enumerate(weeks):
        normalized_week = week_index / max(1, lookback_weeks - 1)

        for profile in profiles:
            state_code = profile.state_code
            smoke_pressure = 0.0
            heat_pressure = 0.0
            humidity_pressure = 0.0
            surge_pressure = 0.0

            if state_code in SMOKE_PRONE_STATES:
                smoke_pressure = max(0.0, normalized_week - 0.62) * 88.0
            if state_code in HEAT_PRONE_STATES:
                heat_pressure = max(0.0, normalized_week - 0.48) * 58.0
            if state_code in HUMIDITY_PRONE_STATES:
                humidity_pressure = max(0.0, normalized_week - 0.52) * 40.0
            if state_code in EARLY_RESP_SURGE_STATES:
                surge_pressure = max(0.0, normalized_week - 0.68) * 52.0

            seasonal = 18.0 * (0.5 + math.sin((week_index / 2.6) + _region_phase(profile.region)))
            activity_noise = _noise(state_code, week_index, 11) * 4.5
            weather_noise = _noise(state_code, week_index, 29) * 5.0
            air_noise = _noise(state_code, week_index, 47) * 6.0

            respiratory_activity = clamp(
                22.0
                + (seasonal * 0.58)
                + (smoke_pressure * 0.32)
                + (humidity_pressure * 0.18)
                + (surge_pressure * 0.52)
                + (profile.size_scale * 12.0)
                + activity_noise,
                8.0,
                97.0,
            )

            previous_activity = previous_activity_by_state.get(state_code, respiratory_activity - 1.0)
            respiratory_trend = clamp(respiratory_activity - previous_activity, -12.0, 12.0)
            previous_activity_by_state[state_code] = respiratory_activity

            temperature_anomaly_f = clamp(
                -6.0,
                18.0,
                -1.0 + (heat_pressure * 0.23) + (humidity_pressure * 0.05) + weather_noise,
            )
            humidity_pct = clamp(
                24.0,
                94.0,
                39.0
                + (humidity_pressure * 0.72)
                + (10.0 if state_code in HUMIDITY_PRONE_STATES else 0.0)
                + (profile.vulnerability_index * 0.12)
                + weather_noise,
            )
            precipitation_index = clamp(
                6.0,
                92.0,
                26.0
                + (humidity_pressure * 0.62)
                + (12.0 if state_code in HUMIDITY_PRONE_STATES else 0.0)
                + (weather_noise * 1.2),
            )
            forecast_temperature_stress = clamp(
                5.0,
                98.0,
                15.0
                + (heat_pressure * 0.98)
                + (humidity_pressure * 0.32)
                + max(temperature_anomaly_f, 0.0) * 1.8
                + weather_noise,
            )

            current_pm25 = clamp(
                4.0,
                76.0,
                6.0 + (smoke_pressure * 0.56) + (8.0 if state_code in SMOKE_PRONE_STATES else 0.0) + air_noise,
            )
            current_aqi = clamp(
                18.0,
                192.0,
                18.0 + (current_pm25 * 1.65) + (smoke_pressure * 0.28) + air_noise,
            )
            forecast_air_quality_stress = clamp(
                5.0,
                99.0,
                10.0 + (smoke_pressure * 1.06) + (current_pm25 * 0.72) + air_noise,
            )

            weekly_signals.append(
                WeeklyStateSignal(
                    week_end=week_end,
                    state_code=state_code,
                    respiratory_activity_index=round(respiratory_activity, 2),
                    respiratory_trend_index=round(respiratory_trend, 2),
                    forecast_temperature_stress=round(forecast_temperature_stress, 2),
                    forecast_air_quality_stress=round(forecast_air_quality_stress, 2),
                    current_aqi=round(current_aqi, 2),
                    current_pm25=round(current_pm25, 2),
                    temperature_anomaly_f=round(temperature_anomaly_f, 2),
                    humidity_pct=round(humidity_pct, 2),
                    precipitation_index=round(precipitation_index, 2),
                )
            )

    return ForecastDataset(
        state_profiles=profiles,
        weekly_signals=tuple(weekly_signals),
        shortage_watch=shortage_watch,
        source_mode="demo",
    )


def export_demo_csv_bundle(
    target_dir: str | Path,
    lookback_weeks: int = DEFAULT_LOOKBACK_WEEKS,
    anchor_date: date | None = None,
) -> Path:
    """Writes a demo CSV bundle that mirrors the local file contract."""

    output_dir = Path(target_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    dataset = build_demo_dataset(lookback_weeks=lookback_weeks, anchor_date=anchor_date)

    profiles_path = output_dir / "state_profiles.csv"
    with profiles_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(
            handle,
            fieldnames=[
                "state_code",
                "state_name",
                "region",
                "size_scale",
                "vulnerability_index",
                "baseline_rx_index",
            ],
        )
        writer.writeheader()
        for profile in dataset.state_profiles:
            writer.writerow(
                {
                    "state_code": profile.state_code,
                    "state_name": profile.state_name,
                    "region": profile.region,
                    "size_scale": profile.size_scale,
                    "vulnerability_index": profile.vulnerability_index,
                    "baseline_rx_index": profile.baseline_rx_index,
                }
            )

    signals_path = output_dir / "weekly_signals.csv"
    with signals_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(
            handle,
            fieldnames=[
                "week_end",
                "state_code",
                "respiratory_activity_index",
                "respiratory_trend_index",
                "forecast_temperature_stress",
                "forecast_air_quality_stress",
                "current_aqi",
                "current_pm25",
                "temperature_anomaly_f",
                "humidity_pct",
                "precipitation_index",
            ],
        )
        writer.writeheader()
        for signal in dataset.weekly_signals:
            writer.writerow(
                {
                    "week_end": signal.week_end.isoformat(),
                    "state_code": signal.state_code,
                    "respiratory_activity_index": signal.respiratory_activity_index,
                    "respiratory_trend_index": signal.respiratory_trend_index,
                    "forecast_temperature_stress": signal.forecast_temperature_stress,
                    "forecast_air_quality_stress": signal.forecast_air_quality_stress,
                    "current_aqi": signal.current_aqi,
                    "current_pm25": signal.current_pm25,
                    "temperature_anomaly_f": signal.temperature_anomaly_f,
                    "humidity_pct": signal.humidity_pct,
                    "precipitation_index": signal.precipitation_index,
                }
            )

    shortage_path = output_dir / "shortage_watch.csv"
    with shortage_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(
            handle,
            fieldnames=["generic_name", "product_label", "status", "severity", "notes"],
        )
        writer.writeheader()
        for item in dataset.shortage_watch:
            writer.writerow(
                {
                    "generic_name": item.generic_name,
                    "product_label": item.product_label,
                    "status": item.status,
                    "severity": item.severity,
                    "notes": item.notes,
                }
            )

    return output_dir

