"""National Weather Service forecast ingest for the respiratory-risk MVP."""

from __future__ import annotations

import csv
import json
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path

from .constants import STATE_FORECAST_POINTS


NWS_API_ROOT = "https://api.weather.gov"
NWS_USER_AGENT = "biopharma-forecast/0.1.0 (+hackathon-weather-demo)"
DEFAULT_WEATHER_MAX_WORKERS = 6


class NwsForecastError(RuntimeError):
    """Raised when the NWS forecast feed cannot be fetched or parsed."""


@dataclass(frozen=True)
class ForecastPoint:
    """Representative state location used for the state-level forecast proxy."""

    state_code: str
    location_name: str
    latitude: float
    longitude: float


@dataclass(frozen=True)
class HourlyForecastPeriod:
    """One hourly NWS forecast period with the fields used by the MVP."""

    start_time: datetime
    temperature_f: float
    relative_humidity_pct: float | None
    precipitation_probability_pct: float | None


@dataclass(frozen=True)
class StateWeatherSummary:
    """Aggregated weather signal for one state's next 7-day forecast."""

    state_code: str
    location_name: str
    source_grid_id: str
    source_grid_x: int
    source_grid_y: int
    forecast_generated_at: datetime
    period_count: int
    avg_temperature_f: float
    max_temperature_f: float
    min_temperature_f: float
    temperature_anomaly_f: float
    humidity_pct: float
    precipitation_index: float
    forecast_temperature_stress: float
    hot_hours: int
    cold_hours: int


@dataclass(frozen=True)
class WeatherBundleSummary:
    """Summary metadata for a batch of state forecast summaries."""

    generated_at_utc: datetime
    summaries: tuple[StateWeatherSummary, ...]
    imputed_states: tuple[str, ...]


def default_forecast_points() -> tuple[ForecastPoint, ...]:
    """Returns the representative forecast locations for all states."""

    return tuple(
        ForecastPoint(
            state_code=state_code,
            location_name=location_name,
            latitude=latitude,
            longitude=longitude,
        )
        for state_code, location_name, latitude, longitude in STATE_FORECAST_POINTS
    )


def _clamp(value: float, lower: float, upper: float) -> float:
    return max(lower, min(upper, value))


def _median(values: list[float], default: float) -> float:
    ordered = sorted(values)
    if not ordered:
        return default
    midpoint = len(ordered) // 2
    if len(ordered) % 2:
        return ordered[midpoint]
    return (ordered[midpoint - 1] + ordered[midpoint]) / 2.0


def _json_headers() -> dict[str, str]:
    return {
        "User-Agent": NWS_USER_AGENT,
        "Accept": "application/geo+json",
    }


def _fetch_json(url: str, *, timeout_seconds: int = 45, retries: int = 3) -> dict[str, object]:
    last_error: Exception | None = None
    for attempt in range(retries):
        request = urllib.request.Request(url, headers=_json_headers())
        try:
            with urllib.request.urlopen(request, timeout=timeout_seconds) as response:
                return json.loads(response.read().decode("utf-8"))
        except urllib.error.HTTPError as exc:
            last_error = exc
            if exc.code in {429, 500, 502, 503, 504} and attempt < retries - 1:
                time.sleep(1.5 * (attempt + 1))
                continue
            raise NwsForecastError(f"NWS request failed for {url} with HTTP {exc.code}.") from exc
        except urllib.error.URLError as exc:
            last_error = exc
            if attempt < retries - 1:
                time.sleep(1.5 * (attempt + 1))
                continue
            raise NwsForecastError(f"Could not reach NWS endpoint: {url}") from exc
    raise NwsForecastError(f"Could not fetch NWS JSON from {url}: {last_error}")


def _parse_iso_datetime(value: str) -> datetime:
    normalized = value.strip().replace("Z", "+00:00")
    try:
        parsed = datetime.fromisoformat(normalized)
    except ValueError as exc:
        raise NwsForecastError(f"Could not parse NWS datetime '{value}'.") from exc
    if parsed.tzinfo is None:
        parsed = parsed.replace(tzinfo=timezone.utc)
    return parsed


def _as_number(value: object) -> float | None:
    if value is None:
        return None
    if isinstance(value, (int, float)):
        return float(value)
    if isinstance(value, dict):
        inner_value = value.get("value")
        if inner_value is None:
            return None
        return _as_number(inner_value)
    return None


def _temperature_to_f(value: float, unit: str) -> float:
    if unit.upper() == "F":
        return value
    if unit.upper() == "C":
        return (value * 9.0 / 5.0) + 32.0
    return value


def _extract_hourly_periods(hourly_payload: dict[str, object]) -> tuple[HourlyForecastPeriod, ...]:
    properties = hourly_payload.get("properties")
    if not isinstance(properties, dict):
        raise NwsForecastError("NWS hourly forecast payload did not contain properties.")

    raw_periods = properties.get("periods")
    if not isinstance(raw_periods, list):
        raise NwsForecastError("NWS hourly forecast payload did not contain periods.")

    periods: list[HourlyForecastPeriod] = []
    for raw_period in raw_periods:
        if not isinstance(raw_period, dict):
            continue
        temperature = raw_period.get("temperature")
        start_time = raw_period.get("startTime")
        temperature_unit = str(raw_period.get("temperatureUnit", "F"))
        if temperature is None or not start_time:
            continue

        humidity = _as_number(raw_period.get("relativeHumidity"))
        precip_probability = _as_number(raw_period.get("probabilityOfPrecipitation"))
        periods.append(
            HourlyForecastPeriod(
                start_time=_parse_iso_datetime(str(start_time)),
                temperature_f=round(_temperature_to_f(float(temperature), temperature_unit), 2),
                relative_humidity_pct=None if humidity is None else round(humidity, 2),
                precipitation_probability_pct=None
                if precip_probability is None
                else round(precip_probability, 2),
            )
        )

    if not periods:
        raise NwsForecastError("NWS hourly forecast payload did not contain usable periods.")

    return tuple(periods)


def summarize_hourly_periods(
    state_code: str,
    location_name: str,
    source_grid_id: str,
    source_grid_x: int,
    source_grid_y: int,
    hourly_periods: tuple[HourlyForecastPeriod, ...],
    *,
    horizon_hours: int = 168,
) -> StateWeatherSummary:
    """Aggregates hourly forecast periods into the weather inputs used by the MVP."""

    selected_periods = hourly_periods[:horizon_hours]
    temperatures = [period.temperature_f for period in selected_periods]
    humidities = [
        period.relative_humidity_pct
        for period in selected_periods
        if period.relative_humidity_pct is not None
    ]
    precipitation_probabilities = [
        period.precipitation_probability_pct
        for period in selected_periods
        if period.precipitation_probability_pct is not None
    ]

    avg_temperature = sum(temperatures) / len(temperatures)
    max_temperature = max(temperatures)
    min_temperature = min(temperatures)
    avg_humidity = _median(humidities, default=52.0) if not humidities else sum(humidities) / len(humidities)
    avg_precip_probability = (
        sum(precipitation_probabilities) / len(precipitation_probabilities)
        if precipitation_probabilities
        else 10.0
    )
    max_precip_probability = max(precipitation_probabilities) if precipitation_probabilities else 10.0
    hot_hours = sum(period.temperature_f >= 90.0 for period in selected_periods)
    cold_hours = sum(period.temperature_f <= 40.0 for period in selected_periods)

    temperature_anomaly = avg_temperature - 72.0
    heat_component = _clamp(max_temperature - 85.0, 0.0, 18.0) * 2.1
    cold_component = _clamp(45.0 - min_temperature, 0.0, 20.0) * 1.7
    humidity_component = _clamp(avg_humidity - 60.0, 0.0, 25.0) * 0.65
    storm_component = _clamp(avg_precip_probability * 0.22, 0.0, 16.0) + _clamp(
        max_precip_probability * 0.12,
        0.0,
        12.0,
    )
    hot_hour_component = min(hot_hours, 30) * 0.45

    forecast_temperature_stress = _clamp(
        14.0
        + heat_component
        + cold_component
        + humidity_component
        + storm_component
        + hot_hour_component,
        0.0,
        100.0,
    )

    return StateWeatherSummary(
        state_code=state_code,
        location_name=location_name,
        source_grid_id=source_grid_id,
        source_grid_x=source_grid_x,
        source_grid_y=source_grid_y,
        forecast_generated_at=selected_periods[0].start_time.astimezone(timezone.utc),
        period_count=len(selected_periods),
        avg_temperature_f=round(avg_temperature, 2),
        max_temperature_f=round(max_temperature, 2),
        min_temperature_f=round(min_temperature, 2),
        temperature_anomaly_f=round(temperature_anomaly, 2),
        humidity_pct=round(avg_humidity, 2),
        precipitation_index=round(avg_precip_probability, 2),
        forecast_temperature_stress=round(forecast_temperature_stress, 2),
        hot_hours=hot_hours,
        cold_hours=cold_hours,
    )


def fetch_state_weather_summary(point: ForecastPoint) -> StateWeatherSummary:
    """Fetches NWS hourly forecast data for one representative state point."""

    points_payload = _fetch_json(
        f"{NWS_API_ROOT}/points/{point.latitude:.4f},{point.longitude:.4f}"
    )
    properties = points_payload.get("properties")
    if not isinstance(properties, dict):
        raise NwsForecastError(f"NWS points lookup failed for {point.state_code}.")

    forecast_hourly_url = properties.get("forecastHourly")
    grid_id = properties.get("gridId")
    grid_x = properties.get("gridX")
    grid_y = properties.get("gridY")
    if not isinstance(forecast_hourly_url, str):
        raise NwsForecastError(f"NWS points payload did not include forecastHourly for {point.state_code}.")
    if not isinstance(grid_id, str) or not isinstance(grid_x, int) or not isinstance(grid_y, int):
        raise NwsForecastError(f"NWS points payload did not include grid metadata for {point.state_code}.")

    hourly_payload = _fetch_json(forecast_hourly_url)
    hourly_periods = _extract_hourly_periods(hourly_payload)
    return summarize_hourly_periods(
        state_code=point.state_code,
        location_name=point.location_name,
        source_grid_id=grid_id,
        source_grid_x=grid_x,
        source_grid_y=grid_y,
        hourly_periods=hourly_periods,
    )


def fetch_state_weather_summaries(
    points: tuple[ForecastPoint, ...] | None = None,
    *,
    max_workers: int = DEFAULT_WEATHER_MAX_WORKERS,
) -> WeatherBundleSummary:
    """Fetches NWS state-level summaries for all configured representative points."""

    representative_points = points or default_forecast_points()
    summaries_by_state: dict[str, StateWeatherSummary] = {}
    failures: dict[str, str] = {}
    generated_at = datetime.now(timezone.utc)

    with ThreadPoolExecutor(max_workers=max_workers) as executor:
        future_map = {
            executor.submit(fetch_state_weather_summary, point): point
            for point in representative_points
        }
        for future in as_completed(future_map):
            point = future_map[future]
            try:
                summary = future.result()
            except NwsForecastError as exc:
                failures[point.state_code] = str(exc)
                continue
            summaries_by_state[summary.state_code] = summary

    if not summaries_by_state:
        raise NwsForecastError("All NWS state weather lookups failed.")

    temperatures = [summary.avg_temperature_f for summary in summaries_by_state.values()]
    humidity_values = [summary.humidity_pct for summary in summaries_by_state.values()]
    precipitation_values = [summary.precipitation_index for summary in summaries_by_state.values()]
    stress_values = [summary.forecast_temperature_stress for summary in summaries_by_state.values()]
    anomaly_values = [summary.temperature_anomaly_f for summary in summaries_by_state.values()]
    hot_hour_values = [summary.hot_hours for summary in summaries_by_state.values()]
    cold_hour_values = [summary.cold_hours for summary in summaries_by_state.values()]

    imputed_states: list[str] = []
    median_summary_values = {
        "avg_temperature_f": _median(temperatures, default=72.0),
        "humidity_pct": _median(humidity_values, default=54.0),
        "precipitation_index": _median(precipitation_values, default=18.0),
        "forecast_temperature_stress": _median(stress_values, default=34.0),
        "temperature_anomaly_f": _median(anomaly_values, default=0.0),
        "hot_hours": int(round(_median([float(value) for value in hot_hour_values], default=4.0))),
        "cold_hours": int(round(_median([float(value) for value in cold_hour_values], default=0.0))),
    }

    for point in representative_points:
        if point.state_code in summaries_by_state:
            continue
        imputed_states.append(point.state_code)
        summaries_by_state[point.state_code] = StateWeatherSummary(
            state_code=point.state_code,
            location_name=point.location_name,
            source_grid_id="IMPUTED",
            source_grid_x=0,
            source_grid_y=0,
            forecast_generated_at=generated_at,
            period_count=0,
            avg_temperature_f=round(median_summary_values["avg_temperature_f"], 2),
            max_temperature_f=round(median_summary_values["avg_temperature_f"] + 6.0, 2),
            min_temperature_f=round(median_summary_values["avg_temperature_f"] - 6.0, 2),
            temperature_anomaly_f=round(median_summary_values["temperature_anomaly_f"], 2),
            humidity_pct=round(median_summary_values["humidity_pct"], 2),
            precipitation_index=round(median_summary_values["precipitation_index"], 2),
            forecast_temperature_stress=round(
                median_summary_values["forecast_temperature_stress"],
                2,
            ),
            hot_hours=median_summary_values["hot_hours"],
            cold_hours=median_summary_values["cold_hours"],
        )

    ordered_summaries = tuple(
        summaries_by_state[state_code]
        for state_code, _location_name, _latitude, _longitude in STATE_FORECAST_POINTS
    )
    return WeatherBundleSummary(
        generated_at_utc=generated_at,
        summaries=ordered_summaries,
        imputed_states=tuple(sorted(imputed_states)),
    )


def write_weather_summary_csv(
    path: str | Path,
    summaries: tuple[StateWeatherSummary, ...],
) -> Path:
    """Writes the latest NWS-derived state summary table to CSV."""

    output_path = Path(path)
    with output_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(
            handle,
            fieldnames=[
                "state_code",
                "location_name",
                "source_grid_id",
                "source_grid_x",
                "source_grid_y",
                "forecast_generated_at_utc",
                "period_count",
                "avg_temperature_f",
                "max_temperature_f",
                "min_temperature_f",
                "temperature_anomaly_f",
                "humidity_pct",
                "precipitation_index",
                "forecast_temperature_stress",
                "hot_hours",
                "cold_hours",
            ],
        )
        writer.writeheader()
        for summary in summaries:
            writer.writerow(
                {
                    "state_code": summary.state_code,
                    "location_name": summary.location_name,
                    "source_grid_id": summary.source_grid_id,
                    "source_grid_x": summary.source_grid_x,
                    "source_grid_y": summary.source_grid_y,
                    "forecast_generated_at_utc": summary.forecast_generated_at.astimezone(timezone.utc).isoformat(),
                    "period_count": summary.period_count,
                    "avg_temperature_f": summary.avg_temperature_f,
                    "max_temperature_f": summary.max_temperature_f,
                    "min_temperature_f": summary.min_temperature_f,
                    "temperature_anomaly_f": summary.temperature_anomaly_f,
                    "humidity_pct": summary.humidity_pct,
                    "precipitation_index": summary.precipitation_index,
                    "forecast_temperature_stress": summary.forecast_temperature_stress,
                    "hot_hours": summary.hot_hours,
                    "cold_hours": summary.cold_hours,
                }
            )
    return output_path
