"""Constants and demo configuration for the respiratory-risk MVP."""

from __future__ import annotations

from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_LOCAL_DATA_DIR = REPO_ROOT / "data" / "local"
DEFAULT_LOOKBACK_WEEKS = 18

STATE_CATALOG = (
    ("AL", "Alabama", "South", 0.28, 57.0, 49.0),
    ("AK", "Alaska", "West", 0.05, 46.0, 34.0),
    ("AZ", "Arizona", "West", 0.45, 52.0, 51.0),
    ("AR", "Arkansas", "South", 0.17, 58.0, 46.0),
    ("CA", "California", "West", 1.00, 45.0, 78.0),
    ("CO", "Colorado", "West", 0.33, 43.0, 44.0),
    ("CT", "Connecticut", "Northeast", 0.22, 54.0, 43.0),
    ("DE", "Delaware", "South", 0.07, 56.0, 38.0),
    ("FL", "Florida", "South", 0.82, 60.0, 70.0),
    ("GA", "Georgia", "South", 0.58, 50.0, 58.0),
    ("HI", "Hawaii", "West", 0.10, 44.0, 32.0),
    ("ID", "Idaho", "West", 0.10, 47.0, 34.0),
    ("IL", "Illinois", "Midwest", 0.68, 49.0, 61.0),
    ("IN", "Indiana", "Midwest", 0.39, 54.0, 50.0),
    ("IA", "Iowa", "Midwest", 0.18, 52.0, 40.0),
    ("KS", "Kansas", "Midwest", 0.16, 50.0, 38.0),
    ("KY", "Kentucky", "South", 0.28, 61.0, 48.0),
    ("LA", "Louisiana", "South", 0.28, 56.0, 49.0),
    ("ME", "Maine", "Northeast", 0.08, 68.0, 36.0),
    ("MD", "Maryland", "South", 0.32, 47.0, 47.0),
    ("MA", "Massachusetts", "Northeast", 0.40, 52.0, 48.0),
    ("MI", "Michigan", "Midwest", 0.56, 55.0, 55.0),
    ("MN", "Minnesota", "Midwest", 0.30, 49.0, 42.0),
    ("MS", "Mississippi", "South", 0.17, 59.0, 43.0),
    ("MO", "Missouri", "Midwest", 0.36, 55.0, 47.0),
    ("MT", "Montana", "West", 0.07, 51.0, 31.0),
    ("NE", "Nebraska", "Midwest", 0.11, 48.0, 35.0),
    ("NV", "Nevada", "West", 0.18, 47.0, 39.0),
    ("NH", "New Hampshire", "Northeast", 0.08, 63.0, 34.0),
    ("NJ", "New Jersey", "Northeast", 0.50, 51.0, 57.0),
    ("NM", "New Mexico", "West", 0.12, 52.0, 35.0),
    ("NY", "New York", "Northeast", 0.78, 50.0, 66.0),
    ("NC", "North Carolina", "South", 0.58, 54.0, 58.0),
    ("ND", "North Dakota", "Midwest", 0.05, 46.0, 30.0),
    ("OH", "Ohio", "Midwest", 0.60, 57.0, 58.0),
    ("OK", "Oklahoma", "South", 0.24, 54.0, 43.0),
    ("OR", "Oregon", "West", 0.26, 51.0, 40.0),
    ("PA", "Pennsylvania", "Northeast", 0.70, 58.0, 60.0),
    ("RI", "Rhode Island", "Northeast", 0.07, 55.0, 34.0),
    ("SC", "South Carolina", "South", 0.30, 56.0, 47.0),
    ("SD", "South Dakota", "Midwest", 0.05, 47.0, 30.0),
    ("TN", "Tennessee", "South", 0.40, 55.0, 51.0),
    ("TX", "Texas", "South", 0.95, 46.0, 76.0),
    ("UT", "Utah", "West", 0.22, 41.0, 37.0),
    ("VT", "Vermont", "Northeast", 0.04, 66.0, 30.0),
    ("VA", "Virginia", "South", 0.50, 50.0, 51.0),
    ("WA", "Washington", "West", 0.46, 48.0, 45.0),
    ("WV", "West Virginia", "South", 0.10, 69.0, 39.0),
    ("WI", "Wisconsin", "Midwest", 0.34, 53.0, 44.0),
    ("WY", "Wyoming", "West", 0.03, 45.0, 27.0),
)

SMOKE_PRONE_STATES = frozenset(
    {"AZ", "CA", "CO", "ID", "MT", "NM", "NV", "OR", "UT", "WA", "WY"}
)
HEAT_PRONE_STATES = frozenset(
    {"AL", "AZ", "CA", "FL", "GA", "LA", "MS", "NM", "NV", "OK", "SC", "TX"}
)
HUMIDITY_PRONE_STATES = frozenset(
    {"AL", "AR", "FL", "GA", "LA", "MS", "NC", "SC", "TN", "TX", "VA"}
)
EARLY_RESP_SURGE_STATES = frozenset({"AL", "FL", "GA", "LA", "MS", "NC", "SC", "TX"})

DEMO_SHORTAGE_WATCH = (
    (
        "albuterol sulfate",
        "Albuterol nebulizer solution",
        "Constrained supply",
        3,
        "Synthetic demo watch item for fast-acting rescue therapy demand.",
    ),
    (
        "budesonide",
        "Budesonide inhalation suspension",
        "Manufacturer allocation",
        4,
        "Synthetic demo watch item tied to maintenance therapy sensitivity.",
    ),
    (
        "ipratropium bromide",
        "Ipratropium inhalation solution",
        "Backorder risk",
        3,
        "Synthetic demo watch item for nebulized respiratory support.",
    ),
    (
        "fluticasone propionate",
        "Fluticasone inhaler",
        "Monitor",
        2,
        "Synthetic demo watch item for inhaled corticosteroid coverage.",
    ),
)

STATE_FORECAST_POINTS = (
    ("AL", "Montgomery", 32.37, -86.30),
    ("AK", "Juneau", 58.30, -134.42),
    ("AZ", "Phoenix", 33.45, -112.07),
    ("AR", "Little Rock", 34.75, -92.29),
    ("CA", "Sacramento", 38.58, -121.49),
    ("CO", "Denver", 39.74, -104.99),
    ("CT", "Hartford", 41.76, -72.67),
    ("DE", "Dover", 39.16, -75.52),
    ("FL", "Tallahassee", 30.44, -84.28),
    ("GA", "Atlanta", 33.75, -84.39),
    ("HI", "Honolulu", 21.31, -157.86),
    ("ID", "Boise", 43.62, -116.20),
    ("IL", "Springfield", 39.80, -89.65),
    ("IN", "Indianapolis", 39.77, -86.16),
    ("IA", "Des Moines", 41.59, -93.62),
    ("KS", "Topeka", 39.05, -95.67),
    ("KY", "Frankfort", 38.20, -84.87),
    ("LA", "Baton Rouge", 30.45, -91.14),
    ("ME", "Augusta", 44.31, -69.78),
    ("MD", "Annapolis", 38.98, -76.49),
    ("MA", "Boston", 42.36, -71.06),
    ("MI", "Lansing", 42.73, -84.55),
    ("MN", "Saint Paul", 44.95, -93.09),
    ("MS", "Jackson", 32.30, -90.18),
    ("MO", "Jefferson City", 38.58, -92.17),
    ("MT", "Helena", 46.59, -112.04),
    ("NE", "Lincoln", 40.81, -96.68),
    ("NV", "Carson City", 39.16, -119.77),
    ("NH", "Concord", 43.21, -71.54),
    ("NJ", "Trenton", 40.22, -74.76),
    ("NM", "Santa Fe", 35.68, -105.94),
    ("NY", "Albany", 42.65, -73.75),
    ("NC", "Raleigh", 35.78, -78.64),
    ("ND", "Bismarck", 46.81, -100.78),
    ("OH", "Columbus", 39.96, -82.99),
    ("OK", "Oklahoma City", 35.47, -97.52),
    ("OR", "Salem", 44.94, -123.03),
    ("PA", "Harrisburg", 40.27, -76.88),
    ("RI", "Providence", 41.82, -71.41),
    ("SC", "Columbia", 34.00, -81.03),
    ("SD", "Pierre", 44.37, -100.35),
    ("TN", "Nashville", 36.16, -86.78),
    ("TX", "Austin", 30.27, -97.74),
    ("UT", "Salt Lake City", 40.76, -111.89),
    ("VT", "Montpelier", 44.26, -72.58),
    ("VA", "Richmond", 37.54, -77.44),
    ("WA", "Olympia", 47.04, -122.90),
    ("WV", "Charleston", 38.35, -81.63),
    ("WI", "Madison", 43.07, -89.40),
    ("WY", "Cheyenne", 41.14, -104.82),
)
