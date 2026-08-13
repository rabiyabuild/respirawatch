"""Blueprint objects for the first hackathon MVP."""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(frozen=True)
class DataSourceSpec:
    """Describes one external data source in the MVP stack."""

    name: str
    role: str
    cadence: str
    geography: str
    access_mode: str
    notes: str


@dataclass(frozen=True)
class MVPBlueprint:
    """Defines the intended problem setup for the hackathon demo."""

    medication_class: str
    geography: str
    cadence: str
    target_definition: str
    core_features: tuple[str, ...] = field(default_factory=tuple)
    sources: tuple[DataSourceSpec, ...] = field(default_factory=tuple)

    def summary(self) -> str:
        return (
            f"Forecast {self.target_definition} for {self.medication_class} "
            f"at {self.geography}-{self.cadence} resolution."
        )


def default_sources() -> tuple[DataSourceSpec, ...]:
    """Returns the priority source stack for the first demo."""

    return (
        DataSourceSpec(
            name="CDC FluView / respiratory surveillance",
            role="Target proxy and respiratory context",
            cadence="weekly",
            geography="state or region, depending on series",
            access_mode="official web dataset or API",
            notes="Best starting point for a respiratory-demand risk prototype.",
        ),
        DataSourceSpec(
            name="NOAA historical weather",
            role="Historical weather features",
            cadence="daily aggregated to weekly",
            geography="station aggregated to state",
            access_mode="official API",
            notes="Use temperature, precipitation, and related summaries.",
        ),
        DataSourceSpec(
            name="U.S. Census",
            role="Population normalization and demographics",
            cadence="annual or periodic",
            geography="state",
            access_mode="official API",
            notes="Adds population and age structure context.",
        ),
        DataSourceSpec(
            name="EPA AirNow / AQS",
            role="Air-quality features",
            cadence="daily or hourly aggregated to weekly",
            geography="reporting area, county, or monitor",
            access_mode="official API or bulk download",
            notes="Most useful for asthma/COPD demand risk.",
        ),
        DataSourceSpec(
            name="CMS Medicare Part D by geography and drug",
            role="Baseline prescription utilization",
            cadence="annual",
            geography="state",
            access_mode="official public-use file or API",
            notes="Useful as a baseline, not as a real-time target.",
        ),
        DataSourceSpec(
            name="FDA drug shortages",
            role="Operational consequence overlay",
            cadence="current status",
            geography="national product-level",
            access_mode="official website or API",
            notes="Helps explain why a surge forecast matters.",
        ),
    )


def default_blueprint() -> MVPBlueprint:
    """Returns the recommended first-pass hackathon setup."""

    return MVPBlueprint(
        medication_class="respiratory",
        geography="state",
        cadence="weekly",
        target_definition="next-week demand risk index",
        core_features=(
            "temperature",
            "humidity",
            "precipitation",
            "aqi",
            "pm25",
            "respiratory_activity",
            "population",
            "pct_age_65_plus",
            "week_of_year",
            "lagged_target",
        ),
        sources=default_sources(),
    )
