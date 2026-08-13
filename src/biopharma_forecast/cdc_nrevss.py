"""CDC NREVSS ingest helpers for the respiratory-risk MVP."""

from __future__ import annotations

import csv
import json
import math
import os
import urllib.error
import urllib.request
from dataclasses import dataclass
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

from .constants import DEFAULT_LOCAL_DATA_DIR
from .demo_data import build_demo_dataset
from .models import ForecastDataset, ShortageWatchItem, StateProfile, WeeklyStateSignal
from .nws_forecast import (
    NwsForecastError,
    WeatherBundleSummary,
    fetch_state_weather_summaries,
    write_weather_summary_csv,
)


CDC_NREVSS_DATASET_ID = "rgnm-fkqb"
CDC_NREVSS_DOWNLOAD_URL = (
    f"https://data.cdc.gov/api/views/{CDC_NREVSS_DATASET_ID}/rows.csv?accessType=DOWNLOAD"
)
DEFAULT_CDC_PATHOGENS = ("RSV", "SARS-CoV-2")


class CdcNrevssError(RuntimeError):
    """Raised when CDC NREVSS data cannot be fetched or parsed cleanly."""


@dataclass(frozen=True)
class CdcRespiratoryObservation:
    """One filtered CDC observation row for a state-week-pathogen."""

    week_end: date
    state_code: str
    pathogen: str
    positivity_3wma: float
    tests_3wma: float
    detections_5wma: float


@dataclass(frozen=True)
class CdcBundleSummary:
    """Metadata about a generated local bundle."""

    bundle_dir: Path
    source_url: str
    dataset_id: str
    pathogens: tuple[str, ...]
    latest_week: date
    lookback_weeks: int
    observation_rows: int
    populated_state_weeks: int
    imputed_state_weeks: int
    state_count: int


def _normalize_header(name: str) -> str:
    return name.strip().lower().replace(" ", "_")


def _normalize_row(row: dict[str, str]) -> dict[str, str]:
    return {_normalize_header(key): value for key, value in row.items()}


def _parse_timestamp_to_date(value: str) -> date:
    cleaned = value.strip()
    if not cleaned:
        raise CdcNrevssError("Encountered an empty timestamp in CDC data.")
    if len(cleaned) >= 10:
        try:
            return date.fromisoformat(cleaned[:10])
        except ValueError:
            pass
    for fmt in ("%m/%d/%Y %I:%M:%S %p", "%m/%d/%Y", "%Y-%m-%d"):
        try:
            return datetime.strptime(cleaned, fmt).date()
        except ValueError:
            continue
    raise CdcNrevssError(f"Could not parse CDC timestamp '{value}'.")


def _parse_float(value: str, *, field_name: str) -> float:
    cleaned = value.strip()
    if not cleaned:
        raise CdcNrevssError(f"Missing CDC field '{field_name}'.")
    try:
        return float(cleaned)
    except ValueError as exc:
        raise CdcNrevssError(
            f"Could not parse CDC field '{field_name}' with value '{value}'."
        ) from exc


def _parse_optional_float(value: str) -> float | None:
    cleaned = value.strip()
    if not cleaned or cleaned in {"*", "NA", "N/A", "null", "NULL"}:
        return None
    try:
        return float(cleaned)
    except ValueError:
        return None


def _median(values: list[float]) -> float:
    ordered = sorted(values)
    if not ordered:
        return 50.0
    mid = len(ordered) // 2
    if len(ordered) % 2:
        return ordered[mid]
    return (ordered[mid - 1] + ordered[mid]) / 2.0


def _clamp(value: float, lower: float, upper: float) -> float:
    return max(lower, min(upper, value))


def _soften_demo_feature(value: float, *, base: float, scale: float, upper: float) -> float:
    """Compresses scaffolded demo features so live CDC signals dominate the blend."""

    return round(_clamp(base + (value * scale), 0.0, upper), 2)


def _http_headers(app_token: str | None = None) -> dict[str, str]:
    headers = {
        "User-Agent": "biopharma-forecast/0.1.0 (+hackathon-cdc-ingest)",
        "Accept": "text/csv",
    }
    token = app_token or os.environ.get("CDC_DATA_APP_TOKEN", "").strip()
    if token:
        headers["X-App-Token"] = token
    return headers


def download_cdc_nrevss_csv(
    url: str = CDC_NREVSS_DOWNLOAD_URL,
    app_token: str | None = None,
    timeout_seconds: int = 60,
) -> str:
    """Downloads the CDC NREVSS CSV payload."""

    request = urllib.request.Request(url, headers=_http_headers(app_token))
    try:
        with urllib.request.urlopen(request, timeout=timeout_seconds) as response:
            return response.read().decode("utf-8")
    except urllib.error.URLError as exc:
        raise CdcNrevssError(
            "Could not download CDC NREVSS data. "
            "Check network access or provide a valid CDC_DATA_APP_TOKEN."
        ) from exc


def parse_cdc_nrevss_csv(
    csv_text: str,
    pathogens: tuple[str, ...] = DEFAULT_CDC_PATHOGENS,
) -> tuple[CdcRespiratoryObservation, ...]:
    """Parses filtered state-level CDC rows from the raw CSV payload."""

    pathogen_set = {pathogen.casefold() for pathogen in pathogens}
    observations: list[CdcRespiratoryObservation] = []

    reader = csv.DictReader(csv_text.splitlines())
    if reader.fieldnames is None:
        raise CdcNrevssError("CDC CSV payload did not contain a header row.")

    for raw_row in reader:
        row = _normalize_row(raw_row)
        level = row.get("level", "").strip().casefold()
        state_code = row.get("state", "").strip().upper()
        pathogen = row.get("pathogen", "").strip()

        if level != "state":
            continue
        if len(state_code) != 2:
            continue
        if pathogen.casefold() not in pathogen_set:
            continue

        positivity_value = _parse_optional_float(
            row.get("percent_pos_3wma", "").strip() or row.get("percent_pos", "").strip()
        )
        tests_value = _parse_optional_float(
            row.get("tests_3wma", "").strip() or row.get("tests", "").strip()
        )
        detections_value = _parse_optional_float(
            row.get("detections_5wma", "").strip() or row.get("detections", "").strip()
        )

        if positivity_value is None or tests_value is None:
            continue

        observations.append(
            CdcRespiratoryObservation(
                week_end=_parse_timestamp_to_date(row.get("mmwrweek_end", "")),
                state_code=state_code,
                pathogen=pathogen,
                positivity_3wma=positivity_value,
                tests_3wma=tests_value,
                detections_5wma=detections_value or 0.0,
            )
        )

    if not observations:
        raise CdcNrevssError(
            "CDC CSV parsed successfully but did not contain matching state-level rows."
        )

    return tuple(observations)


def _score_activity_index(
    observations: tuple[CdcRespiratoryObservation, ...],
    lookback_weeks: int,
) -> tuple[dict[tuple[date, str], float], tuple[date, ...]]:
    grouped: dict[tuple[date, str], list[CdcRespiratoryObservation]] = {}
    for observation in observations:
        grouped.setdefault((observation.week_end, observation.state_code), []).append(observation)

    weeks = sorted({week_end for week_end, _ in grouped})
    if not weeks:
        raise CdcNrevssError("CDC observations did not contain any reporting weeks.")

    selected_weeks = tuple(weeks[-lookback_weeks:])
    selected_week_set = set(selected_weeks)

    raw_scores: dict[tuple[date, str], float] = {}
    for key, entries in grouped.items():
        week_end, _ = key
        if week_end not in selected_week_set:
            continue
        total_tests = sum(max(entry.tests_3wma, 0.0) for entry in entries)
        weighted_positivity = sum(
            entry.positivity_3wma * max(entry.tests_3wma, 0.0) for entry in entries
        )
        positivity = weighted_positivity / total_tests if total_tests > 0 else _median(
            [entry.positivity_3wma for entry in entries]
        )
        test_confidence = 1.0 + min(math.log10(total_tests + 1.0), 3.5) / 7.0
        raw_scores[key] = positivity * test_confidence

    if not raw_scores:
        raise CdcNrevssError("CDC observations did not overlap the requested lookback window.")

    min_score = min(raw_scores.values())
    max_score = max(raw_scores.values())
    span = max(max_score - min_score, 1.0)

    activity_index_by_key: dict[tuple[date, str], float] = {}
    for key, raw_score in raw_scores.items():
        normalized = 15.0 + (80.0 * ((raw_score - min_score) / span))
        activity_index_by_key[key] = round(_clamp(normalized, 0.0, 100.0), 2)

    return activity_index_by_key, selected_weeks


def _impute_activity_matrix(
    demo_dataset: ForecastDataset,
    activity_index_by_key: dict[tuple[date, str], float],
    selected_weeks: tuple[date, ...],
) -> tuple[dict[tuple[date, str], float], int]:
    state_codes = tuple(profile.state_code for profile in demo_dataset.state_profiles)
    week_medians: dict[date, float] = {}
    for week_end in selected_weeks:
        values = [
            value
            for (candidate_week, _state_code), value in activity_index_by_key.items()
            if candidate_week == week_end
        ]
        week_medians[week_end] = round(_median(values), 2)

    completed: dict[tuple[date, str], float] = {}
    imputed_count = 0
    for state_code in state_codes:
        previous_value: float | None = None
        for week_end in selected_weeks:
            key = (week_end, state_code)
            value = activity_index_by_key.get(key)
            if value is None:
                value = previous_value if previous_value is not None else week_medians[week_end]
                imputed_count += 1
            completed[key] = round(value, 2)
            previous_value = value

    return completed, imputed_count


def _append_live_nowcast_row(
    weekly_signals: list[WeeklyStateSignal],
    weather_bundle: WeatherBundleSummary,
    completed_matrix: dict[tuple[date, str], float],
    selected_weeks: tuple[date, ...],
    *,
    analysis_date: date | None = None,
) -> list[WeeklyStateSignal]:
    latest_week = selected_weeks[-1]
    previous_week = selected_weeks[-2] if len(selected_weeks) > 1 else latest_week
    as_of_date = analysis_date or date.today()
    if as_of_date <= latest_week:
        as_of_date = latest_week + timedelta(days=1)

    for summary in weather_bundle.summaries:
        latest_activity = completed_matrix[(latest_week, summary.state_code)]
        previous_activity = completed_matrix.get(
            (previous_week, summary.state_code),
            latest_activity,
        )
        latest_trend = latest_activity - previous_activity
        projected_activity = _clamp(latest_activity + (latest_trend * 0.35), 0.0, 100.0)
        projected_trend = round(projected_activity - latest_activity, 2)
        weekly_signals.append(
            WeeklyStateSignal(
                week_end=as_of_date,
                state_code=summary.state_code,
                respiratory_activity_index=round(projected_activity, 2),
                respiratory_trend_index=projected_trend,
                forecast_temperature_stress=summary.forecast_temperature_stress,
                forecast_air_quality_stress=18.0,
                current_aqi=24.0,
                current_pm25=6.0,
                temperature_anomaly_f=summary.temperature_anomaly_f,
                humidity_pct=summary.humidity_pct,
                precipitation_index=summary.precipitation_index,
            )
        )

    return weekly_signals


def build_cdc_backed_dataset(
    lookback_weeks: int = 18,
    pathogens: tuple[str, ...] = DEFAULT_CDC_PATHOGENS,
    app_token: str | None = None,
) -> tuple[
    ForecastDataset,
    tuple[CdcRespiratoryObservation, ...],
    int,
    WeatherBundleSummary,
]:
    """Builds a local dataset with live CDC respiratory signals."""

    csv_text = download_cdc_nrevss_csv(app_token=app_token)
    observations = parse_cdc_nrevss_csv(csv_text, pathogens=pathogens)
    activity_index_by_key, selected_weeks = _score_activity_index(
        observations,
        lookback_weeks=lookback_weeks,
    )
    latest_week = selected_weeks[-1]
    demo_dataset = build_demo_dataset(
        lookback_weeks=len(selected_weeks),
        anchor_date=latest_week,
    )
    weather_bundle = fetch_state_weather_summaries()
    completed_matrix, imputed_state_weeks = _impute_activity_matrix(
        demo_dataset,
        activity_index_by_key,
        selected_weeks,
    )

    previous_by_state: dict[str, float] = {}
    weekly_signals: list[WeeklyStateSignal] = []
    for signal in demo_dataset.weekly_signals:
        key = (signal.week_end, signal.state_code)
        activity_index = completed_matrix[key]
        previous_value = previous_by_state.get(signal.state_code, activity_index)
        trend_index = round(activity_index - previous_value, 2)
        previous_by_state[signal.state_code] = activity_index
        weekly_signals.append(
            WeeklyStateSignal(
                week_end=signal.week_end,
                state_code=signal.state_code,
                respiratory_activity_index=activity_index,
                respiratory_trend_index=trend_index,
                forecast_temperature_stress=_soften_demo_feature(
                    signal.forecast_temperature_stress,
                    base=18.0,
                    scale=0.28,
                    upper=65.0,
                ),
                forecast_air_quality_stress=_soften_demo_feature(
                    signal.forecast_air_quality_stress,
                    base=16.0,
                    scale=0.22,
                    upper=58.0,
                ),
                current_aqi=_soften_demo_feature(
                    signal.current_aqi,
                    base=18.0,
                    scale=0.20,
                    upper=68.0,
                ),
                current_pm25=_soften_demo_feature(
                    signal.current_pm25,
                    base=3.5,
                    scale=0.14,
                    upper=18.0,
                ),
                temperature_anomaly_f=round(signal.temperature_anomaly_f * 0.35, 2),
                humidity_pct=_soften_demo_feature(
                    signal.humidity_pct,
                    base=28.0,
                    scale=0.30,
                    upper=64.0,
                ),
                precipitation_index=_soften_demo_feature(
                    signal.precipitation_index,
                    base=8.0,
                    scale=0.24,
                    upper=42.0,
                ),
            )
        )
    weekly_signals = _append_live_nowcast_row(
        weekly_signals,
        weather_bundle,
        completed_matrix,
        selected_weeks,
    )

    dataset = ForecastDataset(
        state_profiles=demo_dataset.state_profiles,
        weekly_signals=tuple(weekly_signals),
        shortage_watch=demo_dataset.shortage_watch,
        source_mode="cdc_nrevss_nws_blend",
    )
    return dataset, observations, imputed_state_weeks, weather_bundle


def _write_state_profiles(path: Path, state_profiles: tuple[StateProfile, ...]) -> None:
    with path.open("w", newline="", encoding="utf-8") as handle:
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
        for profile in state_profiles:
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


def _write_weekly_signals(path: Path, weekly_signals: tuple[WeeklyStateSignal, ...]) -> None:
    with path.open("w", newline="", encoding="utf-8") as handle:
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
        for signal in weekly_signals:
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


def _write_shortage_watch(path: Path, shortage_watch: tuple[ShortageWatchItem, ...]) -> None:
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(
            handle,
            fieldnames=["generic_name", "product_label", "status", "severity", "notes"],
        )
        writer.writeheader()
        for item in shortage_watch:
            writer.writerow(
                {
                    "generic_name": item.generic_name,
                    "product_label": item.product_label,
                    "status": item.status,
                    "severity": item.severity,
                    "notes": item.notes,
                }
            )


def _write_filtered_cdc_rows(
    path: Path,
    observations: tuple[CdcRespiratoryObservation, ...],
) -> None:
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(
            handle,
            fieldnames=[
                "week_end",
                "state_code",
                "pathogen",
                "positivity_3wma",
                "tests_3wma",
                "detections_5wma",
            ],
        )
        writer.writeheader()
        for observation in observations:
            writer.writerow(
                {
                    "week_end": observation.week_end.isoformat(),
                    "state_code": observation.state_code,
                    "pathogen": observation.pathogen,
                    "positivity_3wma": observation.positivity_3wma,
                    "tests_3wma": observation.tests_3wma,
                    "detections_5wma": observation.detections_5wma,
                }
            )


def write_cdc_bundle(
    target_dir: str | Path = DEFAULT_LOCAL_DATA_DIR,
    lookback_weeks: int = 18,
    pathogens: tuple[str, ...] = DEFAULT_CDC_PATHOGENS,
    app_token: str | None = None,
) -> CdcBundleSummary:
    """Fetches CDC data and writes a local CSV bundle."""

    output_dir = Path(target_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    try:
        dataset, observations, imputed_state_weeks, weather_bundle = build_cdc_backed_dataset(
            lookback_weeks=lookback_weeks,
            pathogens=pathogens,
            app_token=app_token,
        )
    except NwsForecastError as exc:
        raise CdcNrevssError(f"Could not build NWS weather overlay: {exc}") from exc

    _write_state_profiles(output_dir / "state_profiles.csv", dataset.state_profiles)
    _write_weekly_signals(output_dir / "weekly_signals.csv", dataset.weekly_signals)
    _write_shortage_watch(output_dir / "shortage_watch.csv", dataset.shortage_watch)
    _write_filtered_cdc_rows(output_dir / "cdc_nrevss_state_pathogen.csv", observations)
    write_weather_summary_csv(
        output_dir / "nws_forecast_state_weather.csv",
        weather_bundle.summaries,
    )

    latest_week = max(signal.week_end for signal in dataset.weekly_signals)
    populated_state_weeks = len(dataset.weekly_signals) - imputed_state_weeks

    summary = CdcBundleSummary(
        bundle_dir=output_dir,
        source_url=CDC_NREVSS_DOWNLOAD_URL,
        dataset_id=CDC_NREVSS_DATASET_ID,
        pathogens=tuple(pathogens),
        latest_week=latest_week,
        lookback_weeks=lookback_weeks,
        observation_rows=len(observations),
        populated_state_weeks=populated_state_weeks,
        imputed_state_weeks=imputed_state_weeks,
        state_count=len(dataset.state_profiles),
    )

    metadata_path = output_dir / "cdc_bundle_summary.json"
    metadata_path.write_text(
        json.dumps(
            {
                "source_name": "CDC NREVSS respiratory virus positivity",
                "source_mode": dataset.source_mode,
                "source_url": summary.source_url,
                "dataset_id": summary.dataset_id,
                "generated_at_utc": datetime.now(timezone.utc).isoformat(),
                "weather_source_name": "National Weather Service API hourly forecast",
                "weather_source_url": "https://api.weather.gov",
                "weather_generated_at_utc": weather_bundle.generated_at_utc.isoformat(),
                "weather_imputed_states": list(weather_bundle.imputed_states),
                "pathogens": list(summary.pathogens),
                "latest_week": summary.latest_week.isoformat(),
                "lookback_weeks": summary.lookback_weeks,
                "state_count": summary.state_count,
                "observation_rows": summary.observation_rows,
                "populated_state_weeks": summary.populated_state_weeks,
                "imputed_state_weeks": summary.imputed_state_weeks,
                "notes": (
                    "respiratory_activity_index and respiratory_trend_index are CDC-backed. "
                    "The latest row uses live NWS 7-day forecast weather from representative state "
                    "locations. Air-quality fields remain neutral placeholders until AQI is wired."
                ),
            },
            indent=2,
            sort_keys=True,
        )
        + "\n",
        encoding="utf-8",
    )

    return summary
