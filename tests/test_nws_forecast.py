"""Tests for NWS forecast aggregation."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[1]
SRC_ROOT = REPO_ROOT / "src"
if str(SRC_ROOT) not in sys.path:
    sys.path.insert(0, str(SRC_ROOT))

from biopharma_forecast.nws_forecast import _extract_hourly_periods, summarize_hourly_periods


SAMPLE_HOURLY_PAYLOAD = {
    "properties": {
        "periods": [
            {
                "startTime": "2026-08-13T08:00:00-04:00",
                "temperature": 92,
                "temperatureUnit": "F",
                "relativeHumidity": {"unitCode": "wmoUnit:percent", "value": 72},
                "probabilityOfPrecipitation": {"unitCode": "wmoUnit:percent", "value": 55},
            },
            {
                "startTime": "2026-08-13T09:00:00-04:00",
                "temperature": 94,
                "temperatureUnit": "F",
                "relativeHumidity": {"unitCode": "wmoUnit:percent", "value": 70},
                "probabilityOfPrecipitation": {"unitCode": "wmoUnit:percent", "value": 60},
            },
            {
                "startTime": "2026-08-13T10:00:00-04:00",
                "temperature": 88,
                "temperatureUnit": "F",
                "relativeHumidity": {"unitCode": "wmoUnit:percent", "value": 68},
                "probabilityOfPrecipitation": {"unitCode": "wmoUnit:percent", "value": 45},
            },
            {
                "startTime": "2026-08-13T11:00:00-04:00",
                "temperature": 82,
                "temperatureUnit": "F",
                "relativeHumidity": {"unitCode": "wmoUnit:percent", "value": 62},
                "probabilityOfPrecipitation": {"unitCode": "wmoUnit:percent", "value": 30},
            },
        ]
    }
}


class NwsForecastAggregationTest(unittest.TestCase):
    """Covers the hourly aggregation that powers the weather blend."""

    def test_extract_hourly_periods(self) -> None:
        periods = _extract_hourly_periods(SAMPLE_HOURLY_PAYLOAD)

        self.assertEqual(len(periods), 4)
        self.assertEqual(periods[0].temperature_f, 92)
        self.assertEqual(periods[1].relative_humidity_pct, 70)

    def test_summary_calculates_weather_stress(self) -> None:
        periods = _extract_hourly_periods(SAMPLE_HOURLY_PAYLOAD)
        summary = summarize_hourly_periods(
            state_code="FL",
            location_name="Tallahassee",
            source_grid_id="TAE",
            source_grid_x=10,
            source_grid_y=10,
            hourly_periods=periods,
        )

        self.assertGreater(summary.forecast_temperature_stress, 20.0)
        self.assertGreater(summary.humidity_pct, 60.0)
        self.assertGreater(summary.precipitation_index, 30.0)
        self.assertEqual(summary.hot_hours, 2)


if __name__ == "__main__":
    unittest.main()
