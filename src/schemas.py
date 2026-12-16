"""Machine-readable Pandera validation schemas for the three Drone Analytics datasets."""

from __future__ import annotations

from typing import Final

try:
    import pandera.pandas as pa
except ImportError:  # pragma: no cover - fallback for older pandera versions
    import pandera as pa

from src.config import (
    APPLICATION_TYPES,
    COST_BASIS_VALUES,
    GROWTH_TYPES,
    ISO_COUNTRY_CODE_REGEX,
    ISO_CURRENCY_REGEX,
    ISO_DATE_REGEX,
    MAX_FORECAST_YEAR,
    MAX_GROWTH_END_YEAR,
    MAX_RESEARCH_YEAR,
    MEASUREMENT_TYPES,
    MIN_GROWTH_YEAR,
    MIN_RESEARCH_YEAR,
    PROJECT_STATUSES,
    SOURCE_TYPES,
    URL_REGEX,
    VALUE_UNITS,
    YEAR_TYPES,
)

APPLICATIONS_COLUMNS: Final[list[str]] = [
    "project_id",
    "project_name",
    "application_type",
    "country",
    "country_code",
    "region",
    "location",
    "latitude",
    "longitude",
    "year",
    "year_type",
    "organization",
    "project_status",
    "source_name",
    "source_url",
    "source_type",
    "accessed_at",
    "notes",
]

PERFORMANCE_COLUMNS: Final[list[str]] = [
    "measurement_id",
    "drone_model",
    "manufacturer",
    "application_type",
    "payload_kg",
    "flight_range_km",
    "flight_duration_min",
    "delivery_time_min",
    "operating_cost",
    "currency",
    "cost_basis",
    "measurement_type",
    "measurement_context",
    "measurement_year",
    "source_name",
    "source_url",
    "source_type",
    "accessed_at",
    "notes",
]

MARKET_COLUMNS: Final[list[str]] = [
    "market_record_id",
    "year",
    "country_or_region",
    "market_segment",
    "market_size",
    "revenue",
    "currency",
    "value_unit",
    "growth_rate",
    "growth_type",
    "growth_period_start",
    "growth_period_end",
    "is_forecast",
    "forecast_base_year",
    "source_name",
    "source_url",
    "source_type",
    "accessed_at",
    "notes",
]

EXPECTED_COLUMNS: Final[dict[str, list[str]]] = {
    "applications": APPLICATIONS_COLUMNS,
    "performance": PERFORMANCE_COLUMNS,
    "market": MARKET_COLUMNS,
}


def build_applications_schema() -> pa.DataFrameSchema:
    """Build Pandera schema for Dataset A (Applications)."""
    return pa.DataFrameSchema(
        columns={
            "project_id": pa.Column(
                str,
                nullable=False,
                unique=True,
                checks=pa.Check.str_length(min_value=1),
            ),
            "project_name": pa.Column(
                str,
                nullable=False,
                checks=pa.Check.str_length(min_value=2),
            ),
            "application_type": pa.Column(
                str,
                nullable=False,
                checks=pa.Check.isin(APPLICATION_TYPES),
            ),
            "country": pa.Column(
                str,
                nullable=False,
                checks=pa.Check.str_length(min_value=2),
            ),
            "country_code": pa.Column(
                str,
                nullable=True,
                checks=pa.Check.str_matches(ISO_COUNTRY_CODE_REGEX),
            ),
            "region": pa.Column(str, nullable=True),
            "location": pa.Column(str, nullable=True),
            "latitude": pa.Column(
                float,
                nullable=True,
                coerce=True,
                checks=pa.Check.in_range(-90.0, 90.0),
            ),
            "longitude": pa.Column(
                float,
                nullable=True,
                coerce=True,
                checks=pa.Check.in_range(-180.0, 180.0),
            ),
            "year": pa.Column(
                "Int64",
                nullable=False,
                coerce=True,
                checks=pa.Check.in_range(MIN_RESEARCH_YEAR, MAX_RESEARCH_YEAR),
            ),
            "year_type": pa.Column(
                str,
                nullable=False,
                checks=pa.Check.isin(YEAR_TYPES),
            ),
            "organization": pa.Column(
                str,
                nullable=False,
                checks=pa.Check.str_length(min_value=1),
            ),
            "project_status": pa.Column(
                str,
                nullable=False,
                checks=pa.Check.isin(PROJECT_STATUSES),
            ),
            "source_name": pa.Column(
                str,
                nullable=False,
                checks=pa.Check.str_length(min_value=1),
            ),
            "source_url": pa.Column(
                str,
                nullable=False,
                checks=pa.Check.str_matches(URL_REGEX),
            ),
            "source_type": pa.Column(
                str,
                nullable=False,
                checks=pa.Check.isin(SOURCE_TYPES),
            ),
            "accessed_at": pa.Column(
                str,
                nullable=False,
                checks=pa.Check.str_matches(ISO_DATE_REGEX),
            ),
            "notes": pa.Column(str, nullable=True),
        },
        strict=False,
        coerce=False,
    )


def build_performance_schema() -> pa.DataFrameSchema:
    """Build Pandera schema for Dataset B (Performance)."""
    return pa.DataFrameSchema(
        columns={
            "measurement_id": pa.Column(
                str,
                nullable=False,
                unique=True,
                checks=pa.Check.str_length(min_value=1),
            ),
            "drone_model": pa.Column(
                str,
                nullable=False,
                checks=pa.Check.str_length(min_value=1),
            ),
            "manufacturer": pa.Column(
                str,
                nullable=False,
                checks=pa.Check.str_length(min_value=1),
            ),
            "application_type": pa.Column(
                str,
                nullable=False,
                checks=pa.Check.isin(APPLICATION_TYPES),
            ),
            "payload_kg": pa.Column(
                float,
                nullable=True,
                coerce=True,
                checks=pa.Check.greater_than_or_equal_to(0.0),
            ),
            "flight_range_km": pa.Column(
                float,
                nullable=True,
                coerce=True,
                checks=pa.Check.greater_than_or_equal_to(0.0),
            ),
            "flight_duration_min": pa.Column(
                float,
                nullable=True,
                coerce=True,
                checks=pa.Check.greater_than_or_equal_to(0.0),
            ),
            "delivery_time_min": pa.Column(
                float,
                nullable=True,
                coerce=True,
                checks=pa.Check.greater_than_or_equal_to(0.0),
            ),
            "operating_cost": pa.Column(
                float,
                nullable=True,
                coerce=True,
                checks=pa.Check.greater_than_or_equal_to(0.0),
            ),
            "currency": pa.Column(
                str,
                nullable=True,
                checks=pa.Check.str_matches(ISO_CURRENCY_REGEX),
            ),
            "cost_basis": pa.Column(
                str,
                nullable=True,
                checks=pa.Check.isin(COST_BASIS_VALUES),
            ),
            "measurement_type": pa.Column(
                str,
                nullable=False,
                checks=pa.Check.isin(MEASUREMENT_TYPES),
            ),
            "measurement_context": pa.Column(str, nullable=True),
            "measurement_year": pa.Column(
                "Int64",
                nullable=False,
                coerce=True,
                checks=pa.Check.in_range(MIN_RESEARCH_YEAR, MAX_RESEARCH_YEAR),
            ),
            "source_name": pa.Column(
                str,
                nullable=False,
                checks=pa.Check.str_length(min_value=1),
            ),
            "source_url": pa.Column(
                str,
                nullable=False,
                checks=pa.Check.str_matches(URL_REGEX),
            ),
            "source_type": pa.Column(
                str,
                nullable=False,
                checks=pa.Check.isin(SOURCE_TYPES),
            ),
            "accessed_at": pa.Column(
                str,
                nullable=False,
                checks=pa.Check.str_matches(ISO_DATE_REGEX),
            ),
            "notes": pa.Column(str, nullable=True),
        },
        strict=False,
        coerce=False,
    )


def build_market_schema() -> pa.DataFrameSchema:
    """Build Pandera schema for Dataset C (Market)."""
    return pa.DataFrameSchema(
        columns={
            "market_record_id": pa.Column(
                str,
                nullable=False,
                unique=True,
                checks=pa.Check.str_length(min_value=1),
            ),
            "year": pa.Column(
                "Int64",
                nullable=False,
                coerce=True,
                checks=pa.Check.in_range(MIN_RESEARCH_YEAR, MAX_FORECAST_YEAR),
            ),
            "country_or_region": pa.Column(
                str,
                nullable=False,
                checks=pa.Check.str_length(min_value=2),
            ),
            "market_segment": pa.Column(
                str,
                nullable=False,
                checks=pa.Check.str_length(min_value=2),
            ),
            "market_size": pa.Column(
                float,
                nullable=True,
                coerce=True,
                checks=pa.Check.greater_than_or_equal_to(0.0),
            ),
            "revenue": pa.Column(
                float,
                nullable=True,
                coerce=True,
                checks=pa.Check.greater_than_or_equal_to(0.0),
            ),
            "currency": pa.Column(
                str,
                nullable=True,
                checks=pa.Check.str_matches(ISO_CURRENCY_REGEX),
            ),
            "value_unit": pa.Column(
                str,
                nullable=True,
                checks=pa.Check.isin(VALUE_UNITS),
            ),
            "growth_rate": pa.Column(
                float,
                nullable=True,
                coerce=True,
                checks=pa.Check.in_range(-100.0, 500.0),
            ),
            "growth_type": pa.Column(
                str,
                nullable=True,
                checks=pa.Check.isin(GROWTH_TYPES),
            ),
            "growth_period_start": pa.Column(
                "Int64",
                nullable=True,
                coerce=True,
                checks=pa.Check.in_range(MIN_GROWTH_YEAR, MAX_FORECAST_YEAR),
            ),
            "growth_period_end": pa.Column(
                "Int64",
                nullable=True,
                coerce=True,
                checks=pa.Check.in_range(MIN_RESEARCH_YEAR, MAX_GROWTH_END_YEAR),
            ),
            "is_forecast": pa.Column(
                bool,
                nullable=False,
                coerce=True,
            ),
            "forecast_base_year": pa.Column(
                "Int64",
                nullable=True,
                coerce=True,
                checks=pa.Check.in_range(MIN_RESEARCH_YEAR, MAX_RESEARCH_YEAR),
            ),
            "source_name": pa.Column(
                str,
                nullable=False,
                checks=pa.Check.str_length(min_value=1),
            ),
            "source_url": pa.Column(
                str,
                nullable=False,
                checks=pa.Check.str_matches(URL_REGEX),
            ),
            "source_type": pa.Column(
                str,
                nullable=False,
                checks=pa.Check.isin(SOURCE_TYPES),
            ),
            "accessed_at": pa.Column(
                str,
                nullable=False,
                checks=pa.Check.str_matches(ISO_DATE_REGEX),
            ),
            "notes": pa.Column(str, nullable=True),
        },
        strict=False,
        coerce=False,
    )


def get_schema(dataset_name: str) -> pa.DataFrameSchema:
    """Return the Pandera DataFrameSchema for the given dataset name."""
    builders = {
        "applications": build_applications_schema,
        "performance": build_performance_schema,
        "market": build_market_schema,
    }
    if dataset_name not in builders:
        raise ValueError(
            f"Unknown dataset '{dataset_name}'. Expected one of {tuple(builders)}."
        )
    return builders[dataset_name]()


def get_expected_columns(dataset_name: str) -> list[str]:
    """Return the ordered expected column list for the given dataset name."""
    if dataset_name not in EXPECTED_COLUMNS:
        raise ValueError(
            f"Unknown dataset '{dataset_name}'. Expected one of {tuple(EXPECTED_COLUMNS)}."
        )
    return list(EXPECTED_COLUMNS[dataset_name])
