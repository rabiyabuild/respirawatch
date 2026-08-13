"""Tests for browser-uploaded CSV bundles."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[1]
SRC_ROOT = REPO_ROOT / "src"
if str(SRC_ROOT) not in sys.path:
    sys.path.insert(0, str(SRC_ROOT))

from biopharma_forecast.data_loaders import DataLoadError, load_uploaded_dataset


class UploadedCsvDatasetTest(unittest.TestCase):
    """Covers the upload-mode loader used by the hosted Streamlit app."""

    def test_uploaded_bundle_parses_from_csv_text(self) -> None:
        data_dir = REPO_ROOT / "data" / "local"
        dataset = load_uploaded_dataset(
            state_profiles_csv=(data_dir / "state_profiles.csv").read_text(encoding="utf-8"),
            weekly_signals_csv=(data_dir / "weekly_signals.csv").read_text(encoding="utf-8"),
            shortage_watch_csv=(data_dir / "shortage_watch.csv").read_text(encoding="utf-8"),
        )

        self.assertEqual(dataset.source_mode, "uploaded_csvs")
        self.assertTrue(dataset.state_profiles)
        self.assertTrue(dataset.weekly_signals)
        self.assertTrue(dataset.shortage_watch)

    def test_uploaded_bundle_rejects_unknown_state(self) -> None:
        profiles_csv = "\n".join(
            [
                "state_code,state_name,region,size_scale,vulnerability_index,baseline_rx_index",
                "CA,California,West,1.0,45,78",
            ]
        )
        signals_csv = "\n".join(
            [
                "week_end,state_code,respiratory_activity_index,respiratory_trend_index,forecast_temperature_stress,forecast_air_quality_stress,current_aqi,current_pm25,temperature_anomaly_f,humidity_pct,precipitation_index",
                "2026-08-01,TX,55,52,40,25,38,9,1.2,48,15",
            ]
        )

        with self.assertRaises(DataLoadError):
            load_uploaded_dataset(profiles_csv, signals_csv)


if __name__ == "__main__":
    unittest.main()
