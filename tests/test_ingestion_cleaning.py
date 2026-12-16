"""Unit tests for CSV ingestion and data cleaning."""

from __future__ import annotations

from pathlib import Path

import pandas as pd
import pytest

from src.cleaning import clean_dataset
from src.ingestion import DatasetNotFoundError, SchemaColumnError, load_csv


def test_load_csv_success_and_metadata(
    tmp_path: Path, synthetic_applications_df: pd.DataFrame
) -> None:
    """Verify UTF-8 CSV ingestion preserves rows and captures metadata."""
    csv_path = tmp_path / "applications.csv"
    synthetic_applications_df.to_csv(csv_path, index=False, encoding="utf-8-sig")

    df, metadata = load_csv(csv_path, "applications")

    assert len(df) == 2
    assert metadata.dataset_name == "applications"
    assert metadata.row_count == 2
    assert metadata.missing_columns == []
    assert metadata.encoding == "utf-8-sig"


def test_load_csv_missing_file_raises(tmp_path: Path) -> None:
    """Verify clear error is raised when a raw dataset CSV does not exist."""
    with pytest.raises(DatasetNotFoundError, match="not found"):
        load_csv(tmp_path / "missing.csv", "applications")


def test_load_csv_missing_columns_raises(tmp_path: Path) -> None:
    """Verify SchemaColumnError is raised when expected columns are absent."""
    bad_csv = tmp_path / "bad_applications.csv"
    pd.DataFrame([{"project_id": "SYNTH-1"}]).to_csv(bad_csv, index=False)

    with pytest.raises(SchemaColumnError, match="missing required columns"):
        load_csv(bad_csv, "applications")


def test_clean_applications_normalizes_categories_countries_and_missing_values(
    synthetic_applications_df: pd.DataFrame,
) -> None:
    """Verify whitespace, category aliases, ISO codes, and missing coordinates stay null."""
    cleaned, parse_errors = clean_dataset(synthetic_applications_df, "applications")

    assert parse_errors == {}
    assert cleaned.loc[0, "application_type"] == "cargo"
    assert cleaned.loc[0, "project_status"] == "pilot"
    assert cleaned.loc[0, "country"] == "United States"
    assert cleaned.loc[0, "country_code"] == "US"
    assert cleaned.loc[0, "region"] == "North America"
    assert cleaned.loc[0, "location"] == "Austin, TX"

    # Second row has empty coordinates -> must remain NaN, never 0
    assert cleaned.loc[1, "country"] == "Vietnam"
    assert cleaned.loc[1, "country_code"] == "VN"
    assert cleaned.loc[1, "region"] == "Southeast Asia"
    assert pd.isna(cleaned.loc[1, "latitude"])
    assert pd.isna(cleaned.loc[1, "longitude"])


def test_clean_never_replaces_missing_numeric_with_zero(
    synthetic_performance_df: pd.DataFrame,
) -> None:
    """Missing optional numeric fields must remain NaN, never coerced to 0."""
    df = synthetic_performance_df.copy()
    df.loc[0, "payload_kg"] = "25.0"
    df.loc[0, "flight_range_km"] = "15.0"
    df.loc[0, "flight_duration_min"] = "30.0"

    cleaned, parse_errors = clean_dataset(df, "performance")

    assert parse_errors == {}
    assert pd.isna(cleaned.loc[0, "delivery_time_min"])
    assert pd.isna(cleaned.loc[1, "payload_kg"])
    assert pd.isna(cleaned.loc[1, "operating_cost"])
