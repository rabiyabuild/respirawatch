"""Shared data models for the respiratory medication risk MVP."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date


@dataclass(frozen=True)
class StateProfile:
    """Static context for one state in the forecast panel."""

    state_code: str
    state_name: str
    region: str
    size_scale: float
    vulnerability_index: float
    baseline_rx_index: float


@dataclass(frozen=True)
class WeeklyStateSignal:
    """Weekly respiratory and environmental signals at the state level."""

    week_end: date
    state_code: str
    respiratory_activity_index: float
    respiratory_trend_index: float
    forecast_temperature_stress: float
    forecast_air_quality_stress: float
    current_aqi: float
    current_pm25: float
    temperature_anomaly_f: float
    humidity_pct: float
    precipitation_index: float


@dataclass(frozen=True)
class ShortageWatchItem:
    """Respiratory product watch item used for demo urgency overlays."""

    generic_name: str
    product_label: str
    status: str
    severity: int
    notes: str


@dataclass(frozen=True)
class ForecastDataset:
    """All inputs needed to score the state-week demand-risk outlook."""

    state_profiles: tuple[StateProfile, ...]
    weekly_signals: tuple[WeeklyStateSignal, ...]
    shortage_watch: tuple[ShortageWatchItem, ...]
    source_mode: str = "demo"

    def latest_week(self) -> date:
        return max(signal.week_end for signal in self.weekly_signals)

    def weeks(self) -> tuple[date, ...]:
        return tuple(sorted({signal.week_end for signal in self.weekly_signals}))

    def profiles_by_code(self) -> dict[str, StateProfile]:
        return {profile.state_code: profile for profile in self.state_profiles}


@dataclass(frozen=True)
class ScenarioConfig:
    """Interactive knobs for demo scenario stress testing."""

    respiratory_multiplier: float = 1.0
    weather_multiplier: float = 1.0
    air_quality_multiplier: float = 1.0
    shortage_multiplier: float = 1.0


@dataclass(frozen=True)
class DriverContribution:
    """Weighted score contribution for one explanatory driver."""

    label: str
    raw_value: float
    weighted_points: float


@dataclass(frozen=True)
class ForecastRecord:
    """One state forecast row for the next-week risk outlook."""

    generated_from_week_end: date
    forecast_for_week_end: date
    state_code: str
    state_name: str
    region: str
    risk_score: float
    risk_band: str
    respiratory_activity_index: float
    respiratory_trend_index: float
    forecast_temperature_stress: float
    forecast_air_quality_stress: float
    current_aqi: float
    current_pm25: float
    temperature_anomaly_f: float
    humidity_pct: float
    vulnerability_index: float
    baseline_rx_index: float
    active_shortage_count: int
    active_shortage_products: tuple[str, ...]
    driver_contributions: tuple[DriverContribution, ...]
    rationale: str


@dataclass(frozen=True)
class ForecastSnapshot:
    """Forecast rankings generated from one state-week input slice."""

    generated_from_week_end: date
    forecast_for_week_end: date
    records: tuple[ForecastRecord, ...]
    shortage_watch: tuple[ShortageWatchItem, ...]
    source_mode: str
    scenario: ScenarioConfig


@dataclass(frozen=True)
class ForecastPackage:
    """History plus the latest snapshot for the demo dashboard."""

    latest_snapshot: ForecastSnapshot
    history_snapshots: tuple[ForecastSnapshot, ...]
    state_profiles: tuple[StateProfile, ...]

