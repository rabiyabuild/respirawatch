"""Transparent risk scoring for the respiratory medication forecast MVP."""

from __future__ import annotations

from datetime import timedelta

from .models import (
    DriverContribution,
    ForecastDataset,
    ForecastPackage,
    ForecastRecord,
    ForecastSnapshot,
    ScenarioConfig,
    ShortageWatchItem,
    StateProfile,
    WeeklyStateSignal,
)


RESPIRATORY_ACTIVITY_WEIGHT = 0.34
RESPIRATORY_TREND_WEIGHT = 0.16
WEATHER_WEIGHT = 0.16
AIR_QUALITY_WEIGHT = 0.14
VULNERABILITY_WEIGHT = 0.10
BASELINE_RX_WEIGHT = 0.06
SHORTAGE_WEIGHT = 0.04


def clamp(value: float, lower: float, upper: float) -> float:
    """Constrains a value to an inclusive range."""

    return max(lower, min(upper, value))


def active_shortage_watch(shortage_watch: tuple[ShortageWatchItem, ...]) -> tuple[ShortageWatchItem, ...]:
    """Returns shortage items that should affect urgency scoring."""

    active_statuses = {"resolved", "closed", "cleared"}
    return tuple(
        item
        for item in shortage_watch
        if item.status.strip().lower() not in active_statuses
    )


def risk_band(score: float) -> str:
    """Maps a score to a narrative alert band."""

    if score >= 80.0:
        return "Critical"
    if score >= 68.0:
        return "High"
    if score >= 55.0:
        return "Elevated"
    if score >= 40.0:
        return "Watch"
    return "Stable"


def _shortage_pressure(profile: StateProfile, shortage_items: tuple[ShortageWatchItem, ...]) -> float:
    if not shortage_items:
        return 0.0

    severity_sum = float(sum(item.severity for item in shortage_items))
    return clamp(severity_sum * (5.5 + (profile.baseline_rx_index / 18.0)), 0.0, 100.0)


def _driver_rationale(drivers: tuple[DriverContribution, ...]) -> str:
    labels = [driver.label for driver in drivers[:3]]
    if not labels:
        return "No clear stressors were detected in the current input panel."
    if len(labels) == 1:
        return f"{labels[0]} is the main driver behind the current risk outlook."
    if len(labels) == 2:
        return f"{labels[0]} and {labels[1]} are driving the current risk outlook."
    return f"{labels[0]}, {labels[1]}, and {labels[2]} are driving the current risk outlook."


def score_state_signal(
    profile: StateProfile,
    signal: WeeklyStateSignal,
    shortage_items: tuple[ShortageWatchItem, ...],
    scenario: ScenarioConfig,
) -> ForecastRecord:
    """Scores one state-week signal into a next-week risk record."""

    respiratory_activity = clamp(signal.respiratory_activity_index, 0.0, 100.0)
    respiratory_trend = clamp(50.0 + (signal.respiratory_trend_index * 4.0), 0.0, 100.0)
    weather_pressure = clamp(
        (signal.forecast_temperature_stress * 0.65)
        + (signal.humidity_pct * 0.20)
        + (signal.precipitation_index * 0.15),
        0.0,
        100.0,
    )
    air_quality_pressure = clamp(
        (signal.forecast_air_quality_stress * 0.72)
        + (signal.current_aqi * 0.18)
        + (signal.current_pm25 * 0.35),
        0.0,
        100.0,
    )
    shortage_pressure = _shortage_pressure(profile, shortage_items)

    driver_contributions = (
        DriverContribution(
            label="Respiratory activity",
            raw_value=respiratory_activity,
            weighted_points=RESPIRATORY_ACTIVITY_WEIGHT
            * respiratory_activity
            * scenario.respiratory_multiplier,
        ),
        DriverContribution(
            label="Respiratory trend",
            raw_value=respiratory_trend,
            weighted_points=RESPIRATORY_TREND_WEIGHT
            * respiratory_trend
            * scenario.respiratory_multiplier,
        ),
        DriverContribution(
            label="Weather stress",
            raw_value=weather_pressure,
            weighted_points=WEATHER_WEIGHT * weather_pressure * scenario.weather_multiplier,
        ),
        DriverContribution(
            label="Air-quality stress",
            raw_value=air_quality_pressure,
            weighted_points=AIR_QUALITY_WEIGHT
            * air_quality_pressure
            * scenario.air_quality_multiplier,
        ),
        DriverContribution(
            label="Population vulnerability",
            raw_value=profile.vulnerability_index,
            weighted_points=VULNERABILITY_WEIGHT * profile.vulnerability_index,
        ),
        DriverContribution(
            label="Baseline utilization",
            raw_value=profile.baseline_rx_index,
            weighted_points=BASELINE_RX_WEIGHT * profile.baseline_rx_index,
        ),
        DriverContribution(
            label="Shortage overlay",
            raw_value=shortage_pressure,
            weighted_points=SHORTAGE_WEIGHT * shortage_pressure * scenario.shortage_multiplier,
        ),
    )

    ordered_drivers = tuple(
        sorted(driver_contributions, key=lambda driver: driver.weighted_points, reverse=True)
    )
    score = clamp(
        sum(driver.weighted_points for driver in driver_contributions),
        0.0,
        100.0,
    )

    return ForecastRecord(
        generated_from_week_end=signal.week_end,
        forecast_for_week_end=signal.week_end + timedelta(days=7),
        state_code=profile.state_code,
        state_name=profile.state_name,
        region=profile.region,
        risk_score=round(score, 2),
        risk_band=risk_band(score),
        respiratory_activity_index=signal.respiratory_activity_index,
        respiratory_trend_index=signal.respiratory_trend_index,
        forecast_temperature_stress=signal.forecast_temperature_stress,
        forecast_air_quality_stress=signal.forecast_air_quality_stress,
        current_aqi=signal.current_aqi,
        current_pm25=signal.current_pm25,
        temperature_anomaly_f=signal.temperature_anomaly_f,
        humidity_pct=signal.humidity_pct,
        vulnerability_index=profile.vulnerability_index,
        baseline_rx_index=profile.baseline_rx_index,
        active_shortage_count=len(shortage_items),
        active_shortage_products=tuple(item.product_label for item in shortage_items),
        driver_contributions=ordered_drivers,
        rationale=_driver_rationale(ordered_drivers),
    )


def build_forecast_package(
    dataset: ForecastDataset,
    scenario: ScenarioConfig | None = None,
) -> ForecastPackage:
    """Builds the full forecast history plus the latest snapshot."""

    active_shortages = active_shortage_watch(dataset.shortage_watch)
    scenario_config = scenario or ScenarioConfig()
    profiles_by_code = dataset.profiles_by_code()
    signals_by_week: dict[object, list[WeeklyStateSignal]] = {}

    for signal in dataset.weekly_signals:
        signals_by_week.setdefault(signal.week_end, []).append(signal)

    history_snapshots: list[ForecastSnapshot] = []
    for week_end in sorted(signals_by_week):
        records = [
            score_state_signal(
                profile=profiles_by_code[signal.state_code],
                signal=signal,
                shortage_items=active_shortages,
                scenario=scenario_config,
            )
            for signal in signals_by_week[week_end]
        ]
        ordered_records = tuple(
            sorted(records, key=lambda record: (-record.risk_score, record.state_name))
        )
        history_snapshots.append(
            ForecastSnapshot(
                generated_from_week_end=week_end,
                forecast_for_week_end=week_end + timedelta(days=7),
                records=ordered_records,
                shortage_watch=active_shortages,
                source_mode=dataset.source_mode,
                scenario=scenario_config,
            )
        )

    if not history_snapshots:
        raise ValueError("Dataset must contain at least one weekly signal.")

    return ForecastPackage(
        latest_snapshot=history_snapshots[-1],
        history_snapshots=tuple(history_snapshots),
        state_profiles=dataset.state_profiles,
    )


def state_history(package: ForecastPackage, state_code: str) -> tuple[ForecastRecord, ...]:
    """Returns one state's forecast trend across all historical snapshots."""

    history: list[ForecastRecord] = []
    for snapshot in package.history_snapshots:
        for record in snapshot.records:
            if record.state_code == state_code:
                history.append(record)
                break
    return tuple(history)


def top_hotspots(snapshot: ForecastSnapshot, limit: int = 10) -> tuple[ForecastRecord, ...]:
    """Returns the highest-risk states from a snapshot."""

    return snapshot.records[:limit]

