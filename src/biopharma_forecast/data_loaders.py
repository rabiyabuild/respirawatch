"""CSV-backed loaders plus demo fallbacks for the respiratory-risk MVP."""

from __future__ import annotations

import csv
import io
import json
from datetime import date
from pathlib import Path

from .constants import DEFAULT_LOCAL_DATA_DIR, DEFAULT_LOOKBACK_WEEKS
from .demo_data import build_demo_dataset
from .models import ForecastDataset, ShortageWatchItem, StateProfile, WeeklyStateSignal


class DataLoadError(RuntimeError):
    """Raised when local data is requested but cannot be parsed cleanly."""


def _parse_float(row: dict[str, str], field_name: str) -> float:
    value = row.get(field_name, "").strip()
    if not value:
        raise DataLoadError(f"Missing required numeric field '{field_name}'.")
    try:
        return float(value)
    except ValueError as exc:
        raise DataLoadError(
            f"Could not parse field '{field_name}' with value '{value}' as float."
        ) from exc


def _parse_date(row: dict[str, str], field_name: str) -> date:
    value = row.get(field_name, "").strip()
    if not value:
        raise DataLoadError(f"Missing required date field '{field_name}'.")
    try:
        return date.fromisoformat(value)
    except ValueError as exc:
        raise DataLoadError(
            f"Could not parse field '{field_name}' with value '{value}' as ISO date."
        ) from exc


def _read_rows(path: Path) -> list[dict[str, str]]:
    if not path.exists():
        raise DataLoadError(f"Expected local data file was not found: {path}")

    with path.open("r", encoding="utf-8", newline="") as handle:
        return _read_csv_handle(handle, str(path))


def _read_csv_handle(handle: io.TextIOBase, label: str) -> list[dict[str, str]]:
    reader = csv.DictReader(handle)
    if reader.fieldnames is None:
        raise DataLoadError(f"CSV file has no header row: {label}")
    return list(reader)


def _read_csv_text(contents: str, label: str) -> list[dict[str, str]]:
    with io.StringIO(contents) as handle:
        return _read_csv_handle(handle, label)


def _build_dataset(
    profile_rows: list[dict[str, str]],
    signal_rows: list[dict[str, str]],
    shortage_rows: list[dict[str, str]] | None = None,
    *,
    source_mode: str,
) -> ForecastDataset:
    shortage_rows = shortage_rows or []

    state_profiles = tuple(
        StateProfile(
            state_code=row["state_code"].strip().upper(),
            state_name=row["state_name"].strip(),
            region=row["region"].strip(),
            size_scale=_parse_float(row, "size_scale"),
            vulnerability_index=_parse_float(row, "vulnerability_index"),
            baseline_rx_index=_parse_float(row, "baseline_rx_index"),
        )
        for row in profile_rows
    )

    known_states = {profile.state_code for profile in state_profiles}
    weekly_signals: list[WeeklyStateSignal] = []
    for row in signal_rows:
        state_code = row["state_code"].strip().upper()
        if state_code not in known_states:
            raise DataLoadError(
                f"Signal row references unknown state_code '{state_code}'. "
                "Add it to state_profiles.csv first."
            )
        weekly_signals.append(
            WeeklyStateSignal(
                week_end=_parse_date(row, "week_end"),
                state_code=state_code,
                respiratory_activity_index=_parse_float(row, "respiratory_activity_index"),
                respiratory_trend_index=_parse_float(row, "respiratory_trend_index"),
                forecast_temperature_stress=_parse_float(row, "forecast_temperature_stress"),
                forecast_air_quality_stress=_parse_float(row, "forecast_air_quality_stress"),
                current_aqi=_parse_float(row, "current_aqi"),
                current_pm25=_parse_float(row, "current_pm25"),
                temperature_anomaly_f=_parse_float(row, "temperature_anomaly_f"),
                humidity_pct=_parse_float(row, "humidity_pct"),
                precipitation_index=_parse_float(row, "precipitation_index"),
            )
        )

    shortage_watch = tuple(
        ShortageWatchItem(
            generic_name=row.get("generic_name", "").strip(),
            product_label=row.get("product_label", "").strip(),
            status=row.get("status", "").strip() or "Monitor",
            severity=int(_parse_float(row, "severity")),
            notes=row.get("notes", "").strip(),
        )
        for row in shortage_rows
    )

    return ForecastDataset(
        state_profiles=state_profiles,
        weekly_signals=tuple(weekly_signals),
        shortage_watch=shortage_watch,
        source_mode=source_mode,
    )


def load_uploaded_dataset(
    state_profiles_csv: str,
    weekly_signals_csv: str,
    shortage_watch_csv: str | None = None,
    *,
    source_mode: str = "uploaded_csvs",
) -> ForecastDataset:
    """Builds a dataset from uploaded CSV text instead of local files."""

    profile_rows = _read_csv_text(state_profiles_csv, "state_profiles.csv")
    signal_rows = _read_csv_text(weekly_signals_csv, "weekly_signals.csv")
    shortage_rows = (
        _read_csv_text(shortage_watch_csv, "shortage_watch.csv")
        if shortage_watch_csv and shortage_watch_csv.strip()
        else []
    )
    return _build_dataset(
        profile_rows,
        signal_rows,
        shortage_rows,
        source_mode=source_mode,
    )


def load_local_dataset(data_dir: str | Path = DEFAULT_LOCAL_DATA_DIR) -> ForecastDataset:
    """Loads local CSV files that match the documented contract."""

    directory = Path(data_dir)
    profile_rows = _read_rows(directory / "state_profiles.csv")
    signal_rows = _read_rows(directory / "weekly_signals.csv")

    shortage_path = directory / "shortage_watch.csv"
    shortage_rows = _read_rows(shortage_path) if shortage_path.exists() else []

    source_mode = "local"
    metadata_path = directory / "cdc_bundle_summary.json"
    if metadata_path.exists():
        try:
            metadata = json.loads(metadata_path.read_text(encoding="utf-8"))
            source_mode = str(metadata.get("source_mode", source_mode))
        except json.JSONDecodeError as exc:
            raise DataLoadError(
                f"Could not parse bundle metadata file: {metadata_path}"
            ) from exc

    return _build_dataset(
        profile_rows,
        signal_rows,
        shortage_rows,
        source_mode=source_mode,
    )


def load_dataset(
    mode: str = "auto",
    data_dir: str | Path = DEFAULT_LOCAL_DATA_DIR,
    lookback_weeks: int = DEFAULT_LOOKBACK_WEEKS,
) -> ForecastDataset:
    """Loads local data when present, otherwise falls back to demo mode."""

    normalized_mode = mode.strip().lower()
    if normalized_mode not in {"auto", "demo", "local"}:
        raise DataLoadError(f"Unsupported data mode '{mode}'. Use auto, demo, or local.")

    if normalized_mode == "demo":
        return build_demo_dataset(lookback_weeks=lookback_weeks)

    directory = Path(data_dir)
    required_files = (
        directory / "state_profiles.csv",
        directory / "weekly_signals.csv",
    )
    has_local_bundle = all(path.exists() for path in required_files)

    if normalized_mode == "local":
        return load_local_dataset(directory)

    if has_local_bundle:
        try:
            return load_local_dataset(directory)
        except DataLoadError:
            raise

    return build_demo_dataset(lookback_weeks=lookback_weeks)
