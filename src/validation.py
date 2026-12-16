"""Automated data quality and schema validation for Drone Analytics datasets."""

from __future__ import annotations

import re
from collections import Counter, defaultdict
from dataclasses import dataclass
from datetime import datetime
from typing import Any

import pandas as pd

try:
    import pandera.errors as pa_errors
except ImportError:  # pragma: no cover
    import pandera as pa_errors  # type: ignore[no-redef]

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
    PRIMARY_KEYS,
    PROJECT_STATUSES,
    SOURCE_TYPES,
    URL_REGEX,
    VALUE_UNITS,
    YEAR_TYPES,
)
from src.schemas import get_schema
from src.transformation import detect_duplicates

URL_PATTERN = re.compile(URL_REGEX)
ISO_DATE_PATTERN = re.compile(ISO_DATE_REGEX)
ISO_COUNTRY_PATTERN = re.compile(ISO_COUNTRY_CODE_REGEX)
ISO_CURRENCY_PATTERN = re.compile(ISO_CURRENCY_REGEX)

REQUIRED_COLUMNS: dict[str, tuple[str, ...]] = {
    "applications": (
        "project_id",
        "project_name",
        "application_type",
        "country",
        "year",
        "year_type",
        "organization",
        "project_status",
        "source_name",
        "source_url",
        "source_type",
        "accessed_at",
    ),
    "performance": (
        "measurement_id",
        "drone_model",
        "manufacturer",
        "application_type",
        "measurement_type",
        "measurement_year",
        "source_name",
        "source_url",
        "source_type",
        "accessed_at",
    ),
    "market": (
        "market_record_id",
        "year",
        "country_or_region",
        "market_segment",
        "is_forecast",
        "source_name",
        "source_url",
        "source_type",
        "accessed_at",
    ),
}

NON_NEGATIVE_COLUMNS: dict[str, tuple[str, ...]] = {
    "applications": (),
    "performance": (
        "payload_kg",
        "flight_range_km",
        "flight_duration_min",
        "delivery_time_min",
        "operating_cost",
    ),
    "market": ("market_size", "revenue"),
}


@dataclass
class ValidationResult:
    """Structured outcome of validating a cleaned dataset."""

    dataset_name: str
    valid_df: pd.DataFrame
    rejected_df: pd.DataFrame
    duplicate_count: int
    error_counts: dict[str, int]
    schema_valid: bool
    schema_errors: list[str]


def _is_missing(value: Any) -> bool:
    """Return True if value is None, NaN, pd.NA, or an empty string."""
    if value is None:
        return True
    try:
        if pd.isna(value):
            return True
    except (TypeError, ValueError):
        pass
    return isinstance(value, str) and value.strip() == ""


def _is_valid_iso_date(value: str) -> bool:
    """Check whether value is a valid YYYY-MM-DD calendar date."""
    if not ISO_DATE_PATTERN.match(value):
        return False
    try:
        datetime.strptime(value, "%Y-%m-%d")
        return True
    except ValueError:
        return False


def validate_dataset(
    df: pd.DataFrame,
    dataset_name: str,
    prior_errors: dict[int, list[str]] | None = None,
    allow_synthetic: bool = False,
) -> ValidationResult:
    """Run row-level business rules and Pandera schema validation.

    Invalid records are never silently dropped: they are separated into `rejected_df`
    with a `validation_errors` column detailing every rule violated.
    """
    row_errors: dict[int, list[str]] = defaultdict(list)
    if prior_errors:
        for idx, errs in prior_errors.items():
            row_errors[idx].extend(errs)

    # 1. Duplicate primary key detection
    duplicate_mask = detect_duplicates(df, dataset_name)
    duplicate_count = int(duplicate_mask.sum())
    pk_col = PRIMARY_KEYS[dataset_name]
    for idx in df.index[duplicate_mask]:
        row_errors[idx].append(f"Duplicate primary key in '{pk_col}': '{df.at[idx, pk_col]}'")

    # 2. Row-by-row quality checks
    required_cols = REQUIRED_COLUMNS[dataset_name]
    non_neg_cols = NON_NEGATIVE_COLUMNS[dataset_name]

    for idx in df.index:
        row = df.loc[idx]

        # Required fields
        for col in required_cols:
            if col not in df.columns or _is_missing(row[col]):
                row_errors[idx].append(f"Missing required field '{col}'")

        # Provenance & URL & accessed_at
        if (
            "source_url" in df.columns
            and not _is_missing(row["source_url"])
            and not URL_PATTERN.match(str(row["source_url"]))
        ):
            row_errors[idx].append(f"Invalid URL in 'source_url': '{row['source_url']}'")

        if "source_type" in df.columns and not _is_missing(row["source_type"]):
            source_type = str(row["source_type"])
            if source_type not in SOURCE_TYPES:
                row_errors[idx].append(f"Invalid category in 'source_type': '{source_type}'")
            elif source_type == "synthetic_test" and not allow_synthetic:
                row_errors[idx].append(
                    "Synthetic test data ('synthetic_test') is not permitted in production mode"
                )

        if (
            not allow_synthetic
            and pk_col in df.columns
            and not _is_missing(row[pk_col])
            and str(row[pk_col]).upper().startswith("SYNTH-")
        ):
            row_errors[idx].append(
                "Synthetic record ID ('SYNTH-*') is not permitted in production mode"
            )

        if (
            "accessed_at" in df.columns
            and not _is_missing(row["accessed_at"])
            and not _is_valid_iso_date(str(row["accessed_at"]))
        ):
            row_errors[idx].append(
                f"Invalid ISO date in 'accessed_at': '{row['accessed_at']}'"
            )

        # Non-negative physical / financial measurements
        for col in non_neg_cols:
            if col in df.columns and not _is_missing(row[col]) and float(row[col]) < 0.0:
                row_errors[idx].append(f"Negative value in '{col}': {row[col]}")

        # Dataset-specific rules
        if dataset_name == "applications":
            _validate_applications_row(row, row_errors[idx])
        elif dataset_name == "performance":
            _validate_performance_row(row, row_errors[idx])
        elif dataset_name == "market":
            _validate_market_row(row, row_errors[idx])

    # Split valid vs rejected
    invalid_indices = [idx for idx in df.index if row_errors.get(idx)]
    valid_indices = [idx for idx in df.index if not row_errors.get(idx)]

    valid_df = df.loc[valid_indices].copy().reset_index(drop=True)
    rejected_df = df.loc[invalid_indices].copy()
    if not rejected_df.empty:
        rejected_df["validation_errors"] = [
            "; ".join(row_errors[idx]) for idx in invalid_indices
        ]
    else:
        rejected_df["validation_errors"] = pd.Series(dtype=str)
    rejected_df = rejected_df.reset_index(drop=True)

    # Summarize error categories
    error_counter: Counter[str] = Counter()
    for idx in invalid_indices:
        for msg in row_errors[idx]:
            # Normalize message prefix for summary grouping
            key = msg.split(":", 1)[0].strip()
            error_counter[key] += 1

    # 3. Pandera schema validation on valid_df
    schema = get_schema(dataset_name)
    schema_valid = True
    schema_errors: list[str] = []
    if not valid_df.empty:
        try:
            valid_df = schema.validate(valid_df, lazy=True)
        except pa_errors.SchemaErrors as exc:
            schema_valid = False
            schema_errors = [str(err) for err in exc.schema_errors]
        except pa_errors.SchemaError as exc:
            schema_valid = False
            schema_errors = [str(exc)]

    return ValidationResult(
        dataset_name=dataset_name,
        valid_df=valid_df,
        rejected_df=rejected_df,
        duplicate_count=duplicate_count,
        error_counts=dict(error_counter),
        schema_valid=schema_valid,
        schema_errors=schema_errors,
    )


def _validate_applications_row(row: pd.Series, errors: list[str]) -> None:
    """Apply Dataset A (Applications) domain rules to a single row."""
    if (
        not _is_missing(row.get("application_type"))
        and str(row["application_type"]) not in APPLICATION_TYPES
    ):
        errors.append(f"Invalid category in 'application_type': '{row['application_type']}'")

    if (
        not _is_missing(row.get("project_status"))
        and str(row["project_status"]) not in PROJECT_STATUSES
    ):
        errors.append(f"Invalid category in 'project_status': '{row['project_status']}'")

    if not _is_missing(row.get("year_type")) and str(row["year_type"]) not in YEAR_TYPES:
        errors.append(f"Invalid category in 'year_type': '{row['year_type']}'")

    if not _is_missing(row.get("year")):
        yr = int(row["year"])
        if yr < MIN_RESEARCH_YEAR or yr > MAX_RESEARCH_YEAR:
            errors.append(
                f"Invalid year in 'year': {yr} (expected {MIN_RESEARCH_YEAR}-{MAX_RESEARCH_YEAR})"
            )

    if (
        not _is_missing(row.get("country_code"))
        and not ISO_COUNTRY_PATTERN.match(str(row["country_code"]))
    ):
        errors.append(f"Invalid ISO country code in 'country_code': '{row['country_code']}'")

    lat_missing = _is_missing(row.get("latitude"))
    lon_missing = _is_missing(row.get("longitude"))
    if lat_missing != lon_missing:
        errors.append("Incomplete coordinates: both 'latitude' and 'longitude' must be provided together")
    if not lat_missing:
        lat = float(row["latitude"])
        if lat < -90.0 or lat > 90.0:
            errors.append(f"Invalid coordinate in 'latitude': {lat}")
    if not lon_missing:
        lon = float(row["longitude"])
        if lon < -180.0 or lon > 180.0:
            errors.append(f"Invalid coordinate in 'longitude': {lon}")


def _validate_performance_row(row: pd.Series, errors: list[str]) -> None:
    """Apply Dataset B (Performance) domain rules to a single row."""
    if (
        not _is_missing(row.get("application_type"))
        and str(row["application_type"]) not in APPLICATION_TYPES
    ):
        errors.append(f"Invalid category in 'application_type': '{row['application_type']}'")

    if (
        not _is_missing(row.get("measurement_type"))
        and str(row["measurement_type"]) not in MEASUREMENT_TYPES
    ):
        errors.append(f"Invalid category in 'measurement_type': '{row['measurement_type']}'")

    if not _is_missing(row.get("measurement_year")):
        yr = int(row["measurement_year"])
        if yr < MIN_RESEARCH_YEAR or yr > MAX_RESEARCH_YEAR:
            errors.append(
                f"Invalid year in 'measurement_year': {yr} "
                f"(expected {MIN_RESEARCH_YEAR}-{MAX_RESEARCH_YEAR})"
            )

    has_cost = not _is_missing(row.get("operating_cost"))
    has_currency = not _is_missing(row.get("currency"))
    has_basis = not _is_missing(row.get("cost_basis"))

    if has_cost and not has_currency:
        errors.append("Missing currency information: 'currency' is required when 'operating_cost' is set")
    if has_cost and not has_basis:
        errors.append("Missing cost basis: 'cost_basis' is required when 'operating_cost' is set")

    if has_currency and not ISO_CURRENCY_PATTERN.match(str(row["currency"])):
        errors.append(f"Invalid currency code in 'currency': '{row['currency']}'")

    if has_basis and str(row["cost_basis"]) not in COST_BASIS_VALUES:
        errors.append(f"Invalid category in 'cost_basis': '{row['cost_basis']}'")


def _validate_market_row(row: pd.Series, errors: list[str]) -> None:
    """Apply Dataset C (Market) domain rules to a single row."""
    year_val: int | None = None
    if not _is_missing(row.get("year")):
        year_val = int(row["year"])
        if year_val < MIN_RESEARCH_YEAR or year_val > MAX_FORECAST_YEAR:
            errors.append(
                f"Invalid year in 'year': {year_val} "
                f"(expected {MIN_RESEARCH_YEAR}-{MAX_FORECAST_YEAR})"
            )

    has_size = not _is_missing(row.get("market_size"))
    has_revenue = not _is_missing(row.get("revenue"))
    has_currency = not _is_missing(row.get("currency"))
    has_unit = not _is_missing(row.get("value_unit"))

    if (has_size or has_revenue) and not has_currency:
        errors.append(
            "Missing currency information: 'currency' is required when 'market_size' or 'revenue' is set"
        )
    if (has_size or has_revenue) and not has_unit:
        errors.append(
            "Missing value unit: 'value_unit' is required when 'market_size' or 'revenue' is set"
        )

    if has_currency and not ISO_CURRENCY_PATTERN.match(str(row["currency"])):
        errors.append(f"Invalid currency code in 'currency': '{row['currency']}'")

    if has_unit and str(row["value_unit"]) not in VALUE_UNITS:
        errors.append(f"Invalid category in 'value_unit': '{row['value_unit']}'")

    # Growth rate and growth period checks
    has_growth = not _is_missing(row.get("growth_rate"))
    has_growth_type = not _is_missing(row.get("growth_type"))
    g_start = row.get("growth_period_start")
    g_end = row.get("growth_period_end")
    has_g_start = not _is_missing(g_start)
    has_g_end = not _is_missing(g_end)

    if has_growth:
        gr = float(row["growth_rate"])
        if gr < -100.0 or gr > 500.0:
            errors.append(f"Out-of-range value in 'growth_rate': {gr}")
        if not has_growth_type:
            errors.append("Missing 'growth_type' when 'growth_rate' is provided")

    if has_growth_type:
        g_type = str(row["growth_type"])
        if g_type not in GROWTH_TYPES:
            errors.append(f"Invalid category in 'growth_type': '{g_type}'")
        elif g_type == "cagr" and (not has_g_start or not has_g_end):
            errors.append(
                "Invalid growth period: 'growth_period_start' and 'growth_period_end' are required for CAGR"
            )

    if has_g_start and (int(g_start) < MIN_GROWTH_YEAR or int(g_start) > MAX_FORECAST_YEAR):
        errors.append(f"Invalid year in 'growth_period_start': {int(g_start)}")
    if has_g_end and (int(g_end) < MIN_RESEARCH_YEAR or int(g_end) > MAX_GROWTH_END_YEAR):
        errors.append(f"Invalid year in 'growth_period_end': {int(g_end)}")
    if has_g_start and has_g_end and int(g_start) >= int(g_end):
        errors.append(
            f"Invalid growth period: 'growth_period_start' ({int(g_start)}) "
            f"must be earlier than 'growth_period_end' ({int(g_end)})"
        )

    # Forecast classification rules
    if not _is_missing(row.get("is_forecast")):
        is_fc = bool(row["is_forecast"])
        has_base = not _is_missing(row.get("forecast_base_year"))
        if is_fc:
            if not has_base:
                errors.append(
                    "Forecast classification error: 'forecast_base_year' is required when 'is_forecast' is True"
                )
            else:
                base_yr = int(row["forecast_base_year"])
                if base_yr < MIN_RESEARCH_YEAR or base_yr > MAX_RESEARCH_YEAR:
                    errors.append(f"Invalid year in 'forecast_base_year': {base_yr}")
                if year_val is not None and base_yr > year_val:
                    errors.append(
                        f"Forecast classification error: 'forecast_base_year' ({base_yr}) "
                        f"cannot exceed 'year' ({year_val})"
                    )
        elif has_base:
            errors.append(
                "Forecast classification error: 'forecast_base_year' must be empty when 'is_forecast' is False"
            )
