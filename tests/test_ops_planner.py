"""Tests for the planner workflow layer."""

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
from biopharma_forecast.ops_planner import (
    build_operational_plan,
    operational_briefing,
    operational_plan_to_csv,
)
from biopharma_forecast.pipeline import build_forecast_package


class OpsPlannerTest(unittest.TestCase):
    """Validates the functional product layer above the forecast engine."""

    def test_operational_plan_allocates_units(self) -> None:
        dataset = load_dataset(mode="demo")
        snapshot = build_forecast_package(dataset, scenario=ScenarioConfig()).latest_snapshot
        plan = build_operational_plan(
            snapshot,
            threshold=55.0,
            max_states=5,
            total_buffer_units=12000,
        )

        self.assertEqual(len(plan.alerts), 5)
        self.assertEqual(sum(alert.allocation_units for alert in plan.alerts), 12000)
        self.assertTrue(all(alert.recommended_actions for alert in plan.alerts))

    def test_exports_have_expected_content(self) -> None:
        dataset = load_dataset(mode="demo")
        snapshot = build_forecast_package(dataset, scenario=ScenarioConfig()).latest_snapshot
        plan = build_operational_plan(snapshot, max_states=3, total_buffer_units=9000)

        csv_text = operational_plan_to_csv(plan)
        briefing_text = operational_briefing(plan)

        self.assertIn("state_name", csv_text)
        self.assertIn("Recommended state watchlist", briefing_text)
        self.assertIn(plan.alerts[0].state_name, briefing_text)


if __name__ == "__main__":
    unittest.main()
