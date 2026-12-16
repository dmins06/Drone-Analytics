"""Central configuration, constants, and normalization mappings for Drone Analytics."""

from __future__ import annotations

import os
from pathlib import Path
from typing import Final

# Base paths resolved relative to the repository root
PROJECT_ROOT: Final[Path] = Path(__file__).resolve().parent.parent
DATA_DIR: Final[Path] = PROJECT_ROOT / "data"
RAW_DATA_DIR: Final[Path] = Path(
    os.getenv("DRONE_DATA_RAW_DIR", str(DATA_DIR / "raw"))
)
INTERIM_DATA_DIR: Final[Path] = Path(
    os.getenv("DRONE_DATA_INTERIM_DIR", str(DATA_DIR / "interim"))
)
PROCESSED_DATA_DIR: Final[Path] = Path(
    os.getenv("DRONE_DATA_PROCESSED_DIR", str(DATA_DIR / "processed"))
)
SAMPLE_DATA_DIR: Final[Path] = Path(
    os.getenv("DRONE_DATA_SAMPLE_DIR", str(DATA_DIR / "sample"))
)
TEMPLATES_DIR: Final[Path] = DATA_DIR / "templates"
QUALITY_REPORTS_DIR: Final[Path] = Path(
    os.getenv("DRONE_REPORTS_QUALITY_DIR", str(PROJECT_ROOT / "reports" / "quality"))
)

# Dataset registry
DATASET_NAMES: Final[tuple[str, ...]] = ("applications", "performance", "market")

PRIMARY_KEYS: Final[dict[str, str]] = {
    "applications": "project_id",
    "performance": "measurement_id",
    "market": "market_record_id",
}

DATASET_FILENAMES: Final[dict[str, str]] = {
    "applications": "applications.csv",
    "performance": "performance.csv",
    "market": "market.csv",
}

SAMPLE_FILENAMES: Final[dict[str, str]] = {
    "applications": "applications_sample.csv",
    "performance": "performance_sample.csv",
    "market": "market_sample.csv",
}

# Temporal bounds
MIN_RESEARCH_YEAR: Final[int] = 2015
MAX_RESEARCH_YEAR: Final[int] = 2026
MIN_GROWTH_YEAR: Final[int] = 2010
MAX_FORECAST_YEAR: Final[int] = 2035
MAX_GROWTH_END_YEAR: Final[int] = 2040

# Allowed categorical values
APPLICATION_TYPES: Final[tuple[str, ...]] = (
    "cargo",
    "traffic",
    "surveying",
    "rescue",
)

PROJECT_STATUSES: Final[tuple[str, ...]] = (
    "announced",
    "pilot",
    "active",
    "completed",
    "cancelled",
    "unknown",
)

YEAR_TYPES: Final[tuple[str, ...]] = (
    "launch_year",
    "announcement_year",
    "pilot_start_year",
    "report_year",
    "completion_year",
    "unknown",
)

MEASUREMENT_TYPES: Final[tuple[str, ...]] = (
    "manufacturer_specification",
    "controlled_experiment",
    "field_observation",
)

COST_BASIS_VALUES: Final[tuple[str, ...]] = (
    "per_flight",
    "per_delivery",
    "per_km",
    "per_hour",
    "per_kg_km",
    "annual",
    "other",
)

GROWTH_TYPES: Final[tuple[str, ...]] = ("yoy", "cagr")

VALUE_UNITS: Final[tuple[str, ...]] = (
    "unit",
    "thousand",
    "million",
    "billion",
    "trillion",
    "count",
    "thousands_of_units",
)

SOURCE_TYPES: Final[tuple[str, ...]] = (
    "government_agency",
    "international_organization",
    "peer_reviewed_paper",
    "manufacturer_doc",
    "company_report",
    "market_report",
    "reputable_media",
    "synthetic_test",
)

# Common category aliases mapped to canonical values
APPLICATION_TYPE_ALIASES: Final[dict[str, str]] = {
    "cargo": "cargo",
    "cargo and delivery": "cargo",
    "delivery": "cargo",
    "logistics": "cargo",
    "freight": "cargo",
    "traffic": "traffic",
    "traffic monitoring": "traffic",
    "surveying": "surveying",
    "infrastructure surveying": "surveying",
    "inspection": "surveying",
    "infrastructure inspection": "surveying",
    "rescue": "rescue",
    "emergency": "rescue",
    "emergency response": "rescue",
    "emergency response and rescue": "rescue",
}

PROJECT_STATUS_ALIASES: Final[dict[str, str]] = {
    "announced": "announced",
    "planned": "announced",
    "pilot": "pilot",
    "trial": "pilot",
    "testing": "pilot",
    "active": "active",
    "operational": "active",
    "ongoing": "active",
    "completed": "completed",
    "finished": "completed",
    "cancelled": "cancelled",
    "canceled": "cancelled",
    "discontinued": "cancelled",
    "unknown": "unknown",
}

MEASUREMENT_TYPE_ALIASES: Final[dict[str, str]] = {
    "manufacturer_specification": "manufacturer_specification",
    "manufacturer spec": "manufacturer_specification",
    "spec": "manufacturer_specification",
    "datasheet": "manufacturer_specification",
    "controlled_experiment": "controlled_experiment",
    "experiment": "controlled_experiment",
    "lab": "controlled_experiment",
    "field_observation": "field_observation",
    "field": "field_observation",
    "operational": "field_observation",
}

GROWTH_TYPE_ALIASES: Final[dict[str, str]] = {
    "yoy": "yoy",
    "year-over-year": "yoy",
    "year over year": "yoy",
    "annual": "yoy",
    "cagr": "cagr",
    "compound annual growth rate": "cagr",
}

# Country normalization lookup: lowercased alias -> (Canonical Name, ISO-2, Region)
COUNTRY_METADATA: Final[dict[str, tuple[str, str, str]]] = {
    "united states": ("United States", "US", "North America"),
    "usa": ("United States", "US", "North America"),
    "us": ("United States", "US", "North America"),
    "u.s.": ("United States", "US", "North America"),
    "u.s.a.": ("United States", "US", "North America"),
    "canada": ("Canada", "CA", "North America"),
    "ca": ("Canada", "CA", "North America"),
    "vietnam": ("Vietnam", "VN", "Southeast Asia"),
    "viet nam": ("Vietnam", "VN", "Southeast Asia"),
    "vn": ("Vietnam", "VN", "Southeast Asia"),
    "singapore": ("Singapore", "SG", "Southeast Asia"),
    "sg": ("Singapore", "SG", "Southeast Asia"),
    "thailand": ("Thailand", "TH", "Southeast Asia"),
    "th": ("Thailand", "TH", "Southeast Asia"),
    "indonesia": ("Indonesia", "ID", "Southeast Asia"),
    "id": ("Indonesia", "ID", "Southeast Asia"),
    "malaysia": ("Malaysia", "MY", "Southeast Asia"),
    "my": ("Malaysia", "MY", "Southeast Asia"),
    "philippines": ("Philippines", "PH", "Southeast Asia"),
    "ph": ("Philippines", "PH", "Southeast Asia"),
    "timor-leste": ("Timor-Leste", "TL", "Southeast Asia"),
    "tl": ("Timor-Leste", "TL", "Southeast Asia"),
    "china": ("China", "CN", "East Asia"),
    "cn": ("China", "CN", "East Asia"),
    "japan": ("Japan", "JP", "East Asia"),
    "jp": ("Japan", "JP", "East Asia"),
    "south korea": ("South Korea", "KR", "East Asia"),
    "republic of korea": ("South Korea", "KR", "East Asia"),
    "kr": ("South Korea", "KR", "East Asia"),
    "india": ("India", "IN", "South Asia"),
    "in": ("India", "IN", "South Asia"),
    "australia": ("Australia", "AU", "Oceania"),
    "au": ("Australia", "AU", "Oceania"),
    "new zealand": ("New Zealand", "NZ", "Oceania"),
    "nz": ("New Zealand", "NZ", "Oceania"),
    "united kingdom": ("United Kingdom", "GB", "Europe"),
    "uk": ("United Kingdom", "GB", "Europe"),
    "gb": ("United Kingdom", "GB", "Europe"),
    "germany": ("Germany", "DE", "Europe"),
    "de": ("Germany", "DE", "Europe"),
    "france": ("France", "FR", "Europe"),
    "fr": ("France", "FR", "Europe"),
    "switzerland": ("Switzerland", "CH", "Europe"),
    "ch": ("Switzerland", "CH", "Europe"),
    "netherlands": ("Netherlands", "NL", "Europe"),
    "nl": ("Netherlands", "NL", "Europe"),
    "ireland": ("Ireland", "IE", "Europe"),
    "ie": ("Ireland", "IE", "Europe"),
    "sweden": ("Sweden", "SE", "Europe"),
    "se": ("Sweden", "SE", "Europe"),
    "norway": ("Norway", "NO", "Europe"),
    "no": ("Norway", "NO", "Europe"),
    "rwanda": ("Rwanda", "RW", "Sub-Saharan Africa"),
    "rw": ("Rwanda", "RW", "Sub-Saharan Africa"),
    "ghana": ("Ghana", "GH", "Sub-Saharan Africa"),
    "gh": ("Ghana", "GH", "Sub-Saharan Africa"),
    "kenya": ("Kenya", "KE", "Sub-Saharan Africa"),
    "ke": ("Kenya", "KE", "Sub-Saharan Africa"),
    "malawi": ("Malawi", "MW", "Sub-Saharan Africa"),
    "mw": ("Malawi", "MW", "Sub-Saharan Africa"),
    "united arab emirates": ("United Arab Emirates", "AE", "Middle East and North Africa"),
    "uae": ("United Arab Emirates", "AE", "Middle East and North Africa"),
    "ae": ("United Arab Emirates", "AE", "Middle East and North Africa"),
    "brazil": ("Brazil", "BR", "Latin America and Caribbean"),
    "br": ("Brazil", "BR", "Latin America and Caribbean"),
    "mexico": ("Mexico", "MX", "Latin America and Caribbean"),
    "mx": ("Mexico", "MX", "Latin America and Caribbean"),
}

# Unit conversion factors to canonical units (kg, km, min)
WEIGHT_TO_KG: Final[dict[str, float]] = {
    "kg": 1.0,
    "kilogram": 1.0,
    "kilograms": 1.0,
    "g": 0.001,
    "gram": 0.001,
    "grams": 0.001,
    "lb": 0.45359237,
    "lbs": 0.45359237,
    "pound": 0.45359237,
    "pounds": 0.45359237,
}

DISTANCE_TO_KM: Final[dict[str, float]] = {
    "km": 1.0,
    "kilometer": 1.0,
    "kilometers": 1.0,
    "kilometre": 1.0,
    "kilometres": 1.0,
    "m": 0.001,
    "meter": 0.001,
    "meters": 0.001,
    "mi": 1.609344,
    "mile": 1.609344,
    "miles": 1.609344,
    "nm": 1.852,
    "nmi": 1.852,
}

TIME_TO_MIN: Final[dict[str, float]] = {
    "min": 1.0,
    "mins": 1.0,
    "minute": 1.0,
    "minutes": 1.0,
    "h": 60.0,
    "hr": 60.0,
    "hrs": 60.0,
    "hour": 60.0,
    "hours": 60.0,
    "s": 1.0 / 60.0,
    "sec": 1.0 / 60.0,
    "secs": 1.0 / 60.0,
    "second": 1.0 / 60.0,
    "seconds": 1.0 / 60.0,
}

# Regular expressions for validation
URL_REGEX: Final[str] = r"^https?://[^\s/$.?#].[^\s]*$"
ISO_DATE_REGEX: Final[str] = r"^\d{4}-\d{2}-\d{2}$"
ISO_COUNTRY_CODE_REGEX: Final[str] = r"^[A-Z]{2}$"
ISO_CURRENCY_REGEX: Final[str] = r"^([A-Z]{3}|COUNT)$"
