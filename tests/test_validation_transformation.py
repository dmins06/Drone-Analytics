"""Unit tests for transformation, unit conversion, duplicates, forecasts, and validation."""

from __future__ import annotations

import pandas as pd
import pytest

from src.cleaning import clean_dataset
from src.transformation import normalize_performance_units, separate_market_forecasts
from src.validation import validate_dataset


def test_unit_conversion_and_notes_provenance(
    synthetic_performance_df: pd.DataFrame,
) -> None:
    """Verify lb->kg, mi->km, hr->min conversions and provenance note recording."""
    converted_df, unit_errors = normalize_performance_units(synthetic_performance_df)
    assert unit_errors == {}

    cleaned, parse_errors = clean_dataset(converted_df, "performance")
    assert parse_errors == {}

    assert cleaned.loc[0, "payload_kg"] == pytest.approx(22.0 * 0.45359237, rel=1e-5)
    assert cleaned.loc[0, "flight_range_km"] == pytest.approx(10.0 * 1.609344, rel=1e-5)
    assert cleaned.loc[0, "flight_duration_min"] == pytest.approx(30.0, rel=1e-5)
    assert "Converted payload_kg from '22 lb'" in str(cleaned.loc[0, "notes"])

    result = validate_dataset(cleaned, "performance", allow_synthetic=True)
    assert result.schema_valid is True
    assert len(result.valid_df) == 2
    assert len(result.rejected_df) == 0


def test_unrecognized_unit_is_rejected_not_silently_dropped(
    synthetic_performance_df: pd.DataFrame,
) -> None:
    """Rows with unsupported measurement units must be rejected with explanation."""
    df = synthetic_performance_df.copy()
    df.loc[0, "payload_kg"] = "100 stones"

    converted_df, unit_errors = normalize_performance_units(df)
    cleaned, parse_errors = clean_dataset(converted_df, "performance")
    prior = {
        idx: unit_errors.get(idx, []) + parse_errors.get(idx, [])
        for idx in set(unit_errors) | set(parse_errors)
    }

    result = validate_dataset(
        cleaned, "performance", prior_errors=prior, allow_synthetic=True
    )
    assert len(result.valid_df) == 1
    assert len(result.rejected_df) == 1
    assert "unsupported unit" in result.rejected_df.loc[0, "validation_errors"].lower()


def test_duplicate_primary_keys_detected_and_rejected(
    synthetic_applications_df: pd.DataFrame,
) -> None:
    """Duplicate primary keys keep the first row and reject subsequent duplicates."""
    df = pd.concat(
        [synthetic_applications_df, synthetic_applications_df.iloc[[0]]],
        ignore_index=True,
    )
    cleaned, _ = clean_dataset(df, "applications")
    result = validate_dataset(cleaned, "applications", allow_synthetic=True)

    assert result.duplicate_count == 1
    assert len(result.valid_df) == 2
    assert len(result.rejected_df) == 1
    assert "Duplicate primary key" in result.rejected_df.loc[0, "validation_errors"]


def test_invalid_applications_records_rejected_with_reasons(
    synthetic_applications_df: pd.DataFrame,
) -> None:
    """Invalid category, year, URL, and coordinates must be caught and explained."""
    df = synthetic_applications_df.copy()
    df.loc[0, "application_type"] = "military_strike"
    df.loc[0, "year"] = "2010"
    df.loc[0, "source_url"] = "not-a-valid-url"
    df.loc[0, "latitude"] = "120.5"

    cleaned, _ = clean_dataset(df, "applications")
    result = validate_dataset(cleaned, "applications", allow_synthetic=True)

    assert len(result.valid_df) == 1
    assert len(result.rejected_df) == 1
    err_text = result.rejected_df.loc[0, "validation_errors"]
    assert "application_type" in err_text
    assert "Invalid year" in err_text
    assert "Invalid URL" in err_text
    assert "latitude" in err_text


def test_invalid_performance_negative_and_missing_currency(
    synthetic_performance_df: pd.DataFrame,
) -> None:
    """Negative physical measurements and cost without currency/basis are rejected."""
    df = synthetic_performance_df.copy()
    df.loc[0, "payload_kg"] = "-5.0"
    df.loc[0, "flight_range_km"] = "10.0"
    df.loc[0, "flight_duration_min"] = "20.0"
    df.loc[0, "currency"] = ""
    df.loc[0, "cost_basis"] = ""

    cleaned, _ = clean_dataset(df, "performance")
    result = validate_dataset(cleaned, "performance", allow_synthetic=True)

    assert len(result.valid_df) == 1
    assert len(result.rejected_df) == 1
    err_text = result.rejected_df.loc[0, "validation_errors"]
    assert "Negative value in 'payload_kg'" in err_text
    assert "Missing currency information" in err_text
    assert "Missing cost basis" in err_text


def test_market_forecast_separation_and_growth_period_validation(
    synthetic_market_df: pd.DataFrame,
) -> None:
    """Verify historical/forecast separation and invalid growth/forecast rejection."""
    cleaned, parse_errors = clean_dataset(synthetic_market_df, "market")
    assert parse_errors == {}

    result = validate_dataset(cleaned, "market", allow_synthetic=True)
    assert result.schema_valid is True
    assert len(result.valid_df) == 2

    hist_df, fc_df = separate_market_forecasts(result.valid_df)
    assert len(hist_df) == 1
    assert len(fc_df) == 1
    assert bool(hist_df.loc[0, "is_forecast"]) is False
    assert bool(fc_df.loc[0, "is_forecast"]) is True

    # Break forecast_base_year and growth period
    bad_df = synthetic_market_df.copy()
    bad_df.loc[1, "forecast_base_year"] = ""
    bad_df.loc[1, "growth_period_start"] = "2030"
    bad_df.loc[1, "growth_period_end"] = "2028"

    bad_cleaned, _ = clean_dataset(bad_df, "market")
    bad_result = validate_dataset(bad_cleaned, "market", allow_synthetic=True)
    assert len(bad_result.valid_df) == 1
    assert len(bad_result.rejected_df) == 1
    err_text = bad_result.rejected_df.loc[0, "validation_errors"]
    assert "Forecast classification error" in err_text
    assert "Invalid growth period" in err_text


def test_production_mode_blocks_synthetic_data(
    synthetic_applications_df: pd.DataFrame,
) -> None:
    """Production validation must reject synthetic test fixtures."""
    cleaned, _ = clean_dataset(synthetic_applications_df, "applications")
    result = validate_dataset(cleaned, "applications", allow_synthetic=False)

    assert len(result.valid_df) == 0
    assert len(result.rejected_df) == 2
    assert "not permitted in production mode" in result.rejected_df.loc[0, "validation_errors"]
