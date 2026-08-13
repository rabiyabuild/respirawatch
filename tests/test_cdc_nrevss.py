"""Tests for CDC NREVSS parsing and local bundle shaping."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[1]
SRC_ROOT = REPO_ROOT / "src"
if str(SRC_ROOT) not in sys.path:
    sys.path.insert(0, str(SRC_ROOT))

from biopharma_forecast.cdc_nrevss import (
    DEFAULT_CDC_PATHOGENS,
    _impute_activity_matrix,
    _score_activity_index,
    parse_cdc_nrevss_csv,
)
from biopharma_forecast.demo_data import build_demo_dataset


SAMPLE_CSV = """Mmwrweek_end,Level,State,Pathogen,Percent_Pos_3wma,Tests_3wma,Detections_5wma
2026-07-12T00:00:00.000,State,CA,RSV,12.0,2000,120
2026-07-12T00:00:00.000,State,CA,SARS-CoV-2,6.0,1000,40
2026-07-12T00:00:00.000,State,TX,RSV,7.0,1800,60
2026-07-19T00:00:00.000,State,CA,RSV,14.0,2200,130
2026-07-19T00:00:00.000,State,CA,SARS-CoV-2,5.0,900,35
2026-07-19T00:00:00.000,State,TX,RSV,8.0,1700,70
"""


class CdcNrevssSmokeTest(unittest.TestCase):
    """Validates the CDC parsing and activity shaping logic."""

    def test_parse_filters_state_pathogen_rows(self) -> None:
        observations = parse_cdc_nrevss_csv(SAMPLE_CSV, pathogens=DEFAULT_CDC_PATHOGENS)

        self.assertEqual(len(observations), 6)
        self.assertEqual(observations[0].state_code, "CA")
        self.assertEqual(observations[0].pathogen, "RSV")

    def test_activity_index_and_imputation_cover_demo_panel(self) -> None:
        observations = parse_cdc_nrevss_csv(SAMPLE_CSV, pathogens=DEFAULT_CDC_PATHOGENS)
        activity_index_by_key, selected_weeks = _score_activity_index(
            observations,
            lookback_weeks=2,
        )

        demo_dataset = build_demo_dataset(lookback_weeks=2, anchor_date=selected_weeks[-1])
        completed_matrix, imputed_count = _impute_activity_matrix(
            demo_dataset,
            activity_index_by_key,
            selected_weeks,
        )

        self.assertIn((selected_weeks[-1], "CA"), completed_matrix)
        self.assertIn((selected_weeks[-1], "TX"), completed_matrix)
        self.assertGreater(imputed_count, 0)
        self.assertGreater(completed_matrix[(selected_weeks[-1], "CA")], completed_matrix[(selected_weeks[-1], "TX")])


if __name__ == "__main__":
    unittest.main()
