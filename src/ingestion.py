"""CSV ingestion module with encoding handling, schema column checks, and metadata tracking."""

from __future__ import annotations

from dataclasses import asdict, dataclass
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

import pandas as pd

from src.schemas import get_expected_columns


class DatasetNotFoundError(FileNotFoundError):
    """Raised when an expected raw dataset CSV file is missing."""


class SchemaColumnError(ValueError):
    """Raised when required columns are missing from an ingested CSV file."""


@dataclass(frozen=True)
class IngestionMetadata:
    """Metadata captured during CSV ingestion."""

    dataset_name: str
    file_path: str
    row_count: int
    columns: list[str]
    missing_columns: list[str]
    extra_columns: list[str]
    encoding: str
    ingested_at: str

    def to_dict(self) -> dict[str, Any]:
        """Convert metadata to a JSON-serializable dictionary."""
        return asdict(self)


def _normalize_header(name: str) -> str:
    """Normalize raw CSV header names for comparison."""
    return str(name).strip().lower().replace(" ", "_").replace("-", "_")


def load_csv(
    file_path: Path,
    dataset_name: str,
    expected_columns: list[str] | None = None,
) -> tuple[pd.DataFrame, IngestionMetadata]:
    """Load a raw CSV file without mutating the source file on disk.

    Args:
        file_path: Path to the input CSV file.
        dataset_name: Logical dataset identifier ('applications', 'performance', 'market').
        expected_columns: Optional override for expected column names.

    Returns:
        Tuple of (DataFrame loaded as strings/object, IngestionMetadata).

    Raises:
        DatasetNotFoundError: If the file does not exist.
        SchemaColumnError: If any expected columns are missing.
        UnicodeDecodeError: If the file cannot be decoded as UTF-8.
    """
    path = Path(file_path)
    if not path.exists() or not path.is_file():
        raise DatasetNotFoundError(
            f"Dataset '{dataset_name}' not found at '{path}'. "
            "Ensure M2/M3/M4 have delivered the raw CSV file or run with --sample for testing."
        )

    encoding_used = "utf-8-sig"
    try:
        df = pd.read_csv(
            path,
            dtype=str,
            keep_default_na=False,
            encoding=encoding_used,
        )
    except UnicodeDecodeError:
        encoding_used = "utf-8"
        df = pd.read_csv(
            path,
            dtype=str,
            keep_default_na=False,
            encoding=encoding_used,
        )

    normalized_columns = [_normalize_header(col) for col in df.columns]
    df.columns = normalized_columns

    expected = expected_columns or get_expected_columns(dataset_name)
    missing = [col for col in expected if col not in normalized_columns]
    extra = [col for col in normalized_columns if col not in expected]

    metadata = IngestionMetadata(
        dataset_name=dataset_name,
        file_path=str(path),
        row_count=len(df),
        columns=normalized_columns,
        missing_columns=missing,
        extra_columns=extra,
        encoding=encoding_used,
        ingested_at=datetime.now(UTC).isoformat(),
    )

    if missing:
        raise SchemaColumnError(
            f"Dataset '{dataset_name}' at '{path}' is missing required columns: {missing}"
        )

    return df, metadata
