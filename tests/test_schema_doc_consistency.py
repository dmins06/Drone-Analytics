"""Cross-artifact consistency tests for schemas, docs, templates, and sample data."""

from __future__ import annotations

import csv
from pathlib import Path

import pytest

from src.config import (
    APPLICATION_TYPES,
    DATA_DIR,
    DATASET_NAMES,
    GROWTH_TYPES,
    MEASUREMENT_TYPES,
    PRIMARY_KEYS,
    PROJECT_ROOT,
    PROJECT_STATUSES,
    SAMPLE_FILENAMES,
    TEMPLATES_DIR,
)
from src.schemas import EXPECTED_COLUMNS, get_expected_columns

DATA_DICTIONARY_PATH: Path = PROJECT_ROOT / "docs" / "data_dictionary.md"
SAMPLE_DIR: Path = DATA_DIR / "sample"
PROCESSED_DIR: Path = DATA_DIR / "processed"

CATEGORICAL_CONSTANT_GROUPS: tuple[tuple[str, tuple[str, ...]], ...] = (
    ("APPLICATION_TYPES", APPLICATION_TYPES),
    ("PROJECT_STATUSES", PROJECT_STATUSES),
    ("MEASUREMENT_TYPES", MEASUREMENT_TYPES),
    ("GROWTH_TYPES", GROWTH_TYPES),
)


def _read_csv_header_and_rows(csv_path: Path) -> tuple[list[str], list[dict[str, str]]]:
    """Read a UTF-8 CSV file and return its exact header list and row dicts."""
    with csv_path.open("r", encoding="utf-8", newline="") as handle:
        reader = csv.reader(handle)
        headers = next(reader, [])
        rows = [dict(zip(headers, raw_row, strict=True)) for raw_row in reader]
    return headers, rows


@pytest.mark.parametrize("dataset_name", DATASET_NAMES)
def test_templates_match_expected_columns_and_have_zero_rows(
    dataset_name: str,
) -> None:
    """Verify each CSV template matches schema headers in order and has 0 data rows."""
    template_path = TEMPLATES_DIR / f"{dataset_name}_template.csv"
    assert template_path.is_file(), f"Missing template file: {template_path}"

    headers, rows = _read_csv_header_and_rows(template_path)
    expected_columns = get_expected_columns(dataset_name)

    assert headers == expected_columns, (
        f"Template header mismatch for '{dataset_name}': "
        f"expected {expected_columns}, got {headers}"
    )
    assert len(rows) == 0, (
        f"Template '{template_path.name}' must contain 0 data rows, found {len(rows)}"
    )


@pytest.mark.parametrize("dataset_name", DATASET_NAMES)
def test_sample_csvs_match_expected_columns_and_synthetic_labels(
    dataset_name: str,
) -> None:
    """Verify sample CSV headers match schema and all rows are clearly synthetic."""
    sample_path = SAMPLE_DIR / SAMPLE_FILENAMES[dataset_name]
    assert sample_path.is_file(), f"Missing sample CSV file: {sample_path}"

    headers, rows = _read_csv_header_and_rows(sample_path)
    expected_columns = get_expected_columns(dataset_name)
    primary_key = PRIMARY_KEYS[dataset_name]

    assert headers == expected_columns, (
        f"Sample header mismatch for '{dataset_name}': "
        f"expected {expected_columns}, got {headers}"
    )
    assert len(rows) > 0, f"Sample file '{sample_path.name}' must not be empty"

    for row_idx, row in enumerate(rows, start=1):
        assert row["source_type"] == "synthetic_test", (
            f"{sample_path.name} row {row_idx} has source_type={row['source_type']!r}; "
            "expected 'synthetic_test'"
        )
        assert "SYNTHETIC" in row["notes"], (
            f"{sample_path.name} row {row_idx} notes must contain 'SYNTHETIC': "
            f"{row['notes']!r}"
        )
        assert row[primary_key].startswith("SYNTH-"), (
            f"{sample_path.name} row {row_idx} primary key {primary_key}="
            f"{row[primary_key]!r} must start with 'SYNTH-'"
        )


@pytest.mark.parametrize("dataset_name", DATASET_NAMES)
def test_expected_columns_documented_in_data_dictionary(dataset_name: str) -> None:
    """Verify every column in EXPECTED_COLUMNS is documented in backticks."""
    assert DATA_DICTIONARY_PATH.is_file(), (
        f"Missing data dictionary: {DATA_DICTIONARY_PATH}"
    )
    doc_text = DATA_DICTIONARY_PATH.read_text(encoding="utf-8")

    missing_columns = [
        column
        for column in EXPECTED_COLUMNS[dataset_name]
        if f"`{column}`" not in doc_text
    ]
    assert not missing_columns, (
        f"Columns for '{dataset_name}' missing from {DATA_DICTIONARY_PATH.name} "
        f"in backticks: {missing_columns}"
    )


@pytest.mark.parametrize(
    ("constant_name", "allowed_values"),
    CATEGORICAL_CONSTANT_GROUPS,
)
def test_canonical_categorical_constants_documented_in_data_dictionary(
    constant_name: str,
    allowed_values: tuple[str, ...],
) -> None:
    """Verify every canonical categorical constant value is documented."""
    assert DATA_DICTIONARY_PATH.is_file(), (
        f"Missing data dictionary: {DATA_DICTIONARY_PATH}"
    )
    doc_text = DATA_DICTIONARY_PATH.read_text(encoding="utf-8")

    missing_values = [value for value in allowed_values if f"`{value}`" not in doc_text]
    assert not missing_values, (
        f"Values from {constant_name} missing from {DATA_DICTIONARY_PATH.name}: "
        f"{missing_values}"
    )


def test_processed_dir_contains_no_synthetic_or_unapproved_outputs() -> None:
    """Verify data/processed contains only .gitkeep and no synthetic CSV outputs."""
    assert PROCESSED_DIR.is_dir(), f"Missing processed directory: {PROCESSED_DIR}"

    entries = sorted(entry.name for entry in PROCESSED_DIR.iterdir())
    assert entries == [".gitkeep"], (
        f"Unexpected files in {PROCESSED_DIR}: {entries}. "
        "Only '.gitkeep' is expected before approved production outputs."
    )

    for csv_path in PROCESSED_DIR.glob("*.csv"):
        csv_text = csv_path.read_text(encoding="utf-8")
        assert "SYNTH-" not in csv_text, (
            f"Synthetic primary key marker 'SYNTH-' found in {csv_path}"
        )
        assert "synthetic_test" not in csv_text, (
            f"Synthetic source_type 'synthetic_test' found in {csv_path}"
        )
