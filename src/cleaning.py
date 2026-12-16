"""Data cleaning and standardization utilities for Drone Analytics datasets."""

from __future__ import annotations

import re
from collections import defaultdict
from typing import Any

import numpy as np
import pandas as pd

from src.config import (
    APPLICATION_TYPE_ALIASES,
    COUNTRY_METADATA,
    GROWTH_TYPE_ALIASES,
    MEASUREMENT_TYPE_ALIASES,
    PROJECT_STATUS_ALIASES,
)

WHITESPACE_RE = re.compile(r"\s+")

NUMERIC_FLOAT_COLUMNS: dict[str, tuple[str, ...]] = {
    "applications": ("latitude", "longitude"),
    "performance": (
        "payload_kg",
        "flight_range_km",
        "flight_duration_min",
        "delivery_time_min",
        "operating_cost",
    ),
    "market": ("market_size", "revenue", "growth_rate"),
}

NUMERIC_INT_COLUMNS: dict[str, tuple[str, ...]] = {
    "applications": ("year",),
    "performance": ("measurement_year",),
    "market": (
        "year",
        "growth_period_start",
        "growth_period_end",
        "forecast_base_year",
    ),
}

TRUE_VALUES = {"true", "1", "yes", "y"}
FALSE_VALUES = {"false", "0", "no", "n"}


def normalize_column_names(df: pd.DataFrame) -> pd.DataFrame:
    """Return a copy of the DataFrame with snake_case normalized column names."""
    result = df.copy()
    result.columns = [
        WHITESPACE_RE.sub("_", str(col).strip().lower()).replace("-", "_")
        for col in result.columns
    ]
    return result


def _is_null(value: Any) -> bool:
    """Return True if value is None, NaN, or pd.NA."""
    if value is None:
        return True
    try:
        return bool(pd.isna(value))
    except (TypeError, ValueError):
        return False


def _clean_text_cell(value: Any) -> Any:
    """Normalize whitespace in a single cell; turn empty strings into None."""
    if _is_null(value):
        return None

    text = WHITESPACE_RE.sub(" ", str(value)).strip()
    if text == "" or text.lower() in {"nan", "none", "null"}:
        return None
    return text


def normalize_whitespace(df: pd.DataFrame) -> pd.DataFrame:
    """Trim and collapse whitespace across all string/object columns."""
    result = df.copy()
    for col in result.columns:
        result[col] = result[col].map(_clean_text_cell)
    return result


def _map_alias(value: Any, aliases: dict[str, str]) -> Any:
    """Map lowercased text values through an alias lookup dictionary."""
    if _is_null(value):
        return None
    key = str(value).strip().lower()
    return aliases.get(key, key)


def _norm_lower_token(value: Any) -> Any:
    """Normalize a non-null categorical value to lowercase snake_case."""
    if _is_null(value):
        return None
    return WHITESPACE_RE.sub("_", str(value).strip().lower())


def _norm_upper_token(value: Any) -> Any:
    """Normalize a non-null code value (currency, ISO) to uppercase."""
    if _is_null(value):
        return None
    return str(value).strip().upper()


def standardize_categories(df: pd.DataFrame, dataset_name: str) -> pd.DataFrame:
    """Standardize categorical fields to canonical lowercase tokens."""
    result = df.copy()

    if "application_type" in result.columns:
        result["application_type"] = result["application_type"].map(
            lambda v: _map_alias(v, APPLICATION_TYPE_ALIASES)
        )

    if "source_type" in result.columns:
        result["source_type"] = result["source_type"].map(_norm_lower_token)

    if dataset_name == "applications":
        if "project_status" in result.columns:
            result["project_status"] = result["project_status"].map(
                lambda v: _map_alias(v, PROJECT_STATUS_ALIASES)
            )
        if "year_type" in result.columns:
            result["year_type"] = result["year_type"].map(_norm_lower_token)

    elif dataset_name == "performance":
        if "measurement_type" in result.columns:
            result["measurement_type"] = result["measurement_type"].map(
                lambda v: _map_alias(v, MEASUREMENT_TYPE_ALIASES)
            )
        if "cost_basis" in result.columns:
            result["cost_basis"] = result["cost_basis"].map(_norm_lower_token)
        if "currency" in result.columns:
            result["currency"] = result["currency"].map(_norm_upper_token)

    elif dataset_name == "market":
        if "growth_type" in result.columns:
            result["growth_type"] = result["growth_type"].map(
                lambda v: _map_alias(v, GROWTH_TYPE_ALIASES)
            )
        if "value_unit" in result.columns:
            result["value_unit"] = result["value_unit"].map(_norm_lower_token)
        if "currency" in result.columns:
            result["currency"] = result["currency"].map(_norm_upper_token)
        if "market_segment" in result.columns:
            result["market_segment"] = result["market_segment"].map(_norm_lower_token)

    return result


def standardize_countries(df: pd.DataFrame, dataset_name: str) -> pd.DataFrame:
    """Standardize country names, ISO-2 country codes, and geographic regions."""
    result = df.copy()

    if dataset_name == "applications" and "country" in result.columns:
        canon_countries: list[Any] = []
        canon_codes: list[Any] = []
        canon_regions: list[Any] = []

        for idx in result.index:
            raw_country = result.at[idx, "country"]
            raw_code = result.at[idx, "country_code"] if "country_code" in result.columns else None
            raw_region = result.at[idx, "region"] if "region" in result.columns else None

            lookup = None
            if not _is_null(raw_country):
                lookup = COUNTRY_METADATA.get(str(raw_country).strip().lower())
            if lookup is None and not _is_null(raw_code):
                lookup = COUNTRY_METADATA.get(str(raw_code).strip().lower())

            if lookup is not None:
                canonical_name, iso_code, default_region = lookup
                canon_countries.append(canonical_name)
                canon_codes.append(iso_code)
                canon_regions.append(raw_region if not _is_null(raw_region) else default_region)
            else:
                canon_countries.append(None if _is_null(raw_country) else raw_country)
                canon_codes.append(
                    str(raw_code).strip().upper() if not _is_null(raw_code) else None
                )
                canon_regions.append(None if _is_null(raw_region) else raw_region)

        result["country"] = canon_countries
        if "country_code" in result.columns:
            result["country_code"] = canon_codes
        if "region" in result.columns:
            result["region"] = canon_regions

    elif dataset_name == "market" and "country_or_region" in result.columns:
        standardized: list[Any] = []
        for value in result["country_or_region"]:
            if _is_null(value):
                standardized.append(None)
                continue
            lookup = COUNTRY_METADATA.get(str(value).strip().lower())
            standardized.append(lookup[0] if lookup is not None else value)
        result["country_or_region"] = standardized

    return result


def parse_numeric_columns(
    df: pd.DataFrame,
    dataset_name: str,
) -> tuple[pd.DataFrame, dict[int, list[str]]]:
    """Safely convert numeric columns without replacing missing values with zero.

    Returns:
        Tuple of (DataFrame with parsed numeric columns, mapping row_index -> parse error messages).
    """
    result = df.copy()
    parse_errors: dict[int, list[str]] = defaultdict(list)

    for col in NUMERIC_FLOAT_COLUMNS.get(dataset_name, ()):
        if col not in result.columns:
            continue
        parsed_values: list[float] = []
        for idx, val in result[col].items():
            if val is None or (isinstance(val, float) and np.isnan(val)):
                parsed_values.append(np.nan)
                continue
            if isinstance(val, (int, float, np.number)):
                parsed_values.append(float(val))
                continue
            text = str(val).strip()
            try:
                parsed_values.append(float(text))
            except ValueError:
                parsed_values.append(np.nan)
                parse_errors[idx].append(f"Invalid numeric value in '{col}': '{text}'")
        result[col] = pd.Series(parsed_values, index=result.index, dtype="float64")

    for col in NUMERIC_INT_COLUMNS.get(dataset_name, ()):
        if col not in result.columns:
            continue
        parsed_ints: list[Any] = []
        for idx, val in result[col].items():
            if val is None or (isinstance(val, float) and np.isnan(val)):
                parsed_ints.append(pd.NA)
                continue
            if isinstance(val, (int, np.integer)):
                parsed_ints.append(int(val))
                continue
            text = str(val).strip()
            try:
                as_float = float(text)
                if not as_float.is_integer():
                    raise ValueError("not an integer")
                parsed_ints.append(int(as_float))
            except ValueError:
                parsed_ints.append(pd.NA)
                parse_errors[idx].append(f"Invalid integer value in '{col}': '{text}'")
        result[col] = pd.Series(parsed_ints, index=result.index, dtype="Int64")

    return result, dict(parse_errors)


def parse_boolean_column(
    df: pd.DataFrame,
    column: str,
) -> tuple[pd.DataFrame, dict[int, list[str]]]:
    """Safely parse a boolean column, recording unparseable values for validation."""
    result = df.copy()
    parse_errors: dict[int, list[str]] = defaultdict(list)

    if column not in result.columns:
        return result, {}

    parsed: list[Any] = []
    for idx, val in result[column].items():
        if val is None or (isinstance(val, float) and np.isnan(val)):
            parsed.append(pd.NA)
            continue
        if isinstance(val, (bool, np.bool_)):
            parsed.append(bool(val))
            continue
        lowered = str(val).strip().lower()
        if lowered in TRUE_VALUES:
            parsed.append(True)
        elif lowered in FALSE_VALUES:
            parsed.append(False)
        else:
            parsed.append(pd.NA)
            parse_errors[idx].append(f"Invalid boolean value in '{column}': '{val}'")

    result[column] = pd.Series(parsed, index=result.index, dtype="boolean")
    return result, dict(parse_errors)


def clean_dataset(
    df: pd.DataFrame,
    dataset_name: str,
) -> tuple[pd.DataFrame, dict[int, list[str]]]:
    """Run standard cleaning steps (names, whitespace, categories, countries, types).

    Note: Unit-suffixed numeric values in the performance dataset are expected to be
    normalized by `src.transformation.normalize_performance_units` before numeric parsing
    if raw unit strings are present.
    """
    cleaned = normalize_column_names(df)
    cleaned = normalize_whitespace(cleaned)
    cleaned = standardize_categories(cleaned, dataset_name)
    cleaned = standardize_countries(cleaned, dataset_name)

    cleaned, numeric_errors = parse_numeric_columns(cleaned, dataset_name)
    all_errors: dict[int, list[str]] = defaultdict(list)
    for idx, errs in numeric_errors.items():
        all_errors[idx].extend(errs)

    if dataset_name == "market" and "is_forecast" in cleaned.columns:
        cleaned, bool_errors = parse_boolean_column(cleaned, "is_forecast")
        for idx, errs in bool_errors.items():
            all_errors[idx].extend(errs)

    return cleaned, dict(all_errors)
