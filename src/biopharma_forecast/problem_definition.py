"""Project constants and helper text for the first hackathon MVP."""

PROJECT_NAME = "Biopharma Demand Forecasting"
MVP_MEDICATION_CLASS = "respiratory"
MVP_GEOGRAPHY = "state"
MVP_CADENCE = "weekly"
MVP_TARGET = "next-week demand risk index"

RECOMMENDED_CLAIMS = (
    "Regional demand risk forecasting for weather-sensitive medications.",
    "External-demand signal for planners and distributors.",
    "State-level next-week respiratory medication demand risk.",
)


def mvp_summary() -> str:
    return (
        "Forecast next-week respiratory medication demand risk by state "
        "using weather, air quality, geography, and respiratory activity."
    )


def recommended_positioning() -> str:
    """Returns the safest one-line framing for the project."""

    return (
        "Forecast where respiratory medication demand risk is likely to rise "
        "next week rather than claiming exact production volumes."
    )
