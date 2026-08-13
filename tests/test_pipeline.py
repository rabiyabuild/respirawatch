"""Smoke tests for the respiratory-risk MVP skeleton."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[1]
SRC_ROOT = REPO_ROOT / "src"
if str(SRC_ROOT) not in sys.path:
    sys.path.insert(0, str(SRC_ROOT))

from biopharma_forecast.data_loaders import load_dataset
from biopharma_forecast.models import ScenarioConfig
from biopharma_forecast.pipeline import build_forecast_package, state_history


class ForecastPipelineSmokeTest(unittest.TestCase):
    """Covers the demo data path that powers the hackathon skeleton."""

    def test_demo_snapshot_builds_ranked_records(self) -> None:
        dataset = load_dataset(mode="demo")
        package = build_forecast_package(dataset, scenario=ScenarioConfig())
        snapshot = package.latest_snapshot

        self.assertGreaterEqual(len(snapshot.records), 50)
        self.assertEqual(len(snapshot.records), len(dataset.state_profiles))
        self.assertGreater(snapshot.records[0].risk_score, snapshot.records[-1].risk_score)
        self.assertLessEqual(snapshot.records[0].risk_score, 100.0)
        self.assertTrue(snapshot.shortage_watch)

    def test_state_history_matches_snapshot_count(self) -> None:
        dataset = load_dataset(mode="demo")
        package = build_forecast_package(dataset, scenario=ScenarioConfig())
        history = state_history(package, "CA")

        self.assertEqual(len(history), len(package.history_snapshots))
        self.assertTrue(all(record.state_code == "CA" for record in history))
        self.assertTrue(all(history[index].forecast_for_week_end < history[index + 1].forecast_for_week_end for index in range(len(history) - 1)))


if __name__ == "__main__":
    unittest.main()

