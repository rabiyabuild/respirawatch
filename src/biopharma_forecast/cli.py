"""CLI utilities for the respiratory-risk MVP skeleton."""

from __future__ import annotations

import argparse
import os
from pathlib import Path

from .constants import DEFAULT_LOCAL_DATA_DIR
from .cdc_nrevss import CdcNrevssError, DEFAULT_CDC_PATHOGENS, write_cdc_bundle
from .data_loaders import DataLoadError, load_dataset
from .demo_data import export_demo_csv_bundle
from .models import ScenarioConfig
from .pipeline import build_forecast_package, top_hotspots


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Generate a respiratory medication demand-risk snapshot."
    )
    parser.add_argument(
        "--mode",
        default="auto",
        choices=("auto", "demo", "local"),
        help="Choose whether to use local CSVs, demo data, or auto-detect.",
    )
    parser.add_argument(
        "--data-dir",
        default=str(DEFAULT_LOCAL_DATA_DIR),
        help="Directory that contains state_profiles.csv and weekly_signals.csv.",
    )
    parser.add_argument(
        "--top",
        type=int,
        default=8,
        help="Number of hotspot states to print.",
    )
    parser.add_argument(
        "--respiratory-multiplier",
        type=float,
        default=1.0,
        help="Scenario multiplier for respiratory activity and trend.",
    )
    parser.add_argument(
        "--weather-multiplier",
        type=float,
        default=1.0,
        help="Scenario multiplier for weather stress.",
    )
    parser.add_argument(
        "--air-quality-multiplier",
        type=float,
        default=1.0,
        help="Scenario multiplier for air-quality stress.",
    )
    parser.add_argument(
        "--shortage-multiplier",
        type=float,
        default=1.0,
        help="Scenario multiplier for shortage overlay pressure.",
    )
    parser.add_argument(
        "--seed-local-bundle",
        metavar="DIR",
        help="Write a demo CSV bundle to DIR and exit.",
    )
    parser.add_argument(
        "--build-cdc-bundle",
        metavar="DIR",
        help="Fetch CDC NREVSS plus live NWS forecast data and write a local CSV bundle to DIR.",
    )
    parser.add_argument(
        "--cdc-weeks",
        type=int,
        default=18,
        help="Number of reporting weeks to include in the CDC bundle.",
    )
    parser.add_argument(
        "--cdc-pathogens",
        default=",".join(DEFAULT_CDC_PATHOGENS),
        help="Comma-separated CDC pathogen names to include, for example RSV,SARS-CoV-2.",
    )
    parser.add_argument(
        "--cdc-app-token",
        default=os.environ.get("CDC_DATA_APP_TOKEN", ""),
        help="Optional Socrata app token for data.cdc.gov.",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    """Runs the forecast snapshot CLI."""

    parser = build_parser()
    args = parser.parse_args(argv)

    if args.seed_local_bundle:
        output_dir = export_demo_csv_bundle(Path(args.seed_local_bundle))
        print(f"Wrote demo CSV bundle to {output_dir}")
        return 0

    if args.build_cdc_bundle:
        pathogens = tuple(
            item.strip()
            for item in args.cdc_pathogens.split(",")
            if item.strip()
        )
        try:
            summary = write_cdc_bundle(
                target_dir=Path(args.build_cdc_bundle),
                lookback_weeks=args.cdc_weeks,
                pathogens=pathogens,
                app_token=args.cdc_app_token or None,
            )
        except CdcNrevssError as exc:
            parser.exit(status=2, message=f"{exc}\n")

        print(f"Wrote CDC-backed local bundle to {summary.bundle_dir}")
        print(f"Dataset: {summary.dataset_id}")
        print(f"Latest reporting week: {summary.latest_week.isoformat()}")
        print(f"Pathogens: {', '.join(summary.pathogens)}")
        print(f"State count: {summary.state_count}")
        print(f"CDC observation rows: {summary.observation_rows}")
        print(f"Populated state-weeks: {summary.populated_state_weeks}")
        print(f"Imputed state-weeks: {summary.imputed_state_weeks}")
        return 0

    scenario = ScenarioConfig(
        respiratory_multiplier=args.respiratory_multiplier,
        weather_multiplier=args.weather_multiplier,
        air_quality_multiplier=args.air_quality_multiplier,
        shortage_multiplier=args.shortage_multiplier,
    )

    try:
        dataset = load_dataset(mode=args.mode, data_dir=args.data_dir)
    except DataLoadError as exc:
        parser.exit(status=2, message=f"{exc}\n")

    package = build_forecast_package(dataset, scenario=scenario)
    snapshot = package.latest_snapshot

    print(
        "Localized shortage early warning for respiratory meds "
        f"| source={snapshot.source_mode}"
    )
    print(
        f"Generated from week ending {snapshot.generated_from_week_end.isoformat()} "
        f"for forecast week ending {snapshot.forecast_for_week_end.isoformat()}"
    )
    print()

    for index, record in enumerate(top_hotspots(snapshot, limit=args.top), start=1):
        drivers = ", ".join(driver.label for driver in record.driver_contributions[:3])
        print(
            f"{index:>2}. {record.state_name:<15} "
            f"{record.risk_score:>5.1f}  {record.risk_band:<8}  {drivers}"
        )

    if snapshot.shortage_watch:
        print()
        print("Active respiratory watch items:")
        for item in snapshot.shortage_watch:
            print(f"- {item.product_label} [{item.status}]")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
