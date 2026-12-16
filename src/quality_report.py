"""Automated data quality report generation in JSON and Markdown formats."""

from __future__ import annotations

import json
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

import pandas as pd

from src.ingestion import IngestionMetadata
from src.validation import ValidationResult


def build_quality_report(
    cleaned_df: pd.DataFrame,
    validation_result: ValidationResult,
    ingestion_metadata: IngestionMetadata,
    mode: str = "production",
) -> dict[str, Any]:
    """Construct a structured quality report dictionary for a single dataset."""
    total_records = len(cleaned_df)
    valid_records = len(validation_result.valid_df)
    rejected_records = len(validation_result.rejected_df)

    missing_values: dict[str, dict[str, Any]] = {}
    column_completeness: dict[str, float] = {}

    for col in cleaned_df.columns:
        missing_count = int(cleaned_df[col].isna().sum())
        missing_pct = round((missing_count / total_records * 100.0), 2) if total_records > 0 else 0.0
        completeness_pct = round(100.0 - missing_pct, 2) if total_records > 0 else 0.0
        missing_values[col] = {
            "missing_count": missing_count,
            "missing_pct": missing_pct,
        }
        column_completeness[col] = completeness_pct

    source_by_name: dict[str, int] = {}
    source_by_type: dict[str, int] = {}
    if not validation_result.valid_df.empty:
        if "source_name" in validation_result.valid_df.columns:
            source_by_name = {
                str(k): int(v)
                for k, v in validation_result.valid_df["source_name"].value_counts(dropna=True).items()
            }
        if "source_type" in validation_result.valid_df.columns:
            source_by_type = {
                str(k): int(v)
                for k, v in validation_result.valid_df["source_type"].value_counts(dropna=True).items()
            }

    return {
        "dataset_name": validation_result.dataset_name,
        "mode": mode,
        "source_file": ingestion_metadata.file_path,
        "processed_at": datetime.now(UTC).isoformat(),
        "total_records": total_records,
        "valid_records": valid_records,
        "rejected_records": rejected_records,
        "duplicate_records": validation_result.duplicate_count,
        "pass_rate_pct": round((valid_records / total_records * 100.0), 2)
        if total_records > 0
        else 0.0,
        "schema_validation_passed": validation_result.schema_valid,
        "schema_errors": validation_result.schema_errors,
        "missing_values": missing_values,
        "column_completeness": column_completeness,
        "validation_errors": validation_result.error_counts,
        "source_coverage": {
            "unique_sources": len(source_by_name),
            "by_source_name": source_by_name,
            "by_source_type": source_by_type,
        },
        "ingestion_metadata": ingestion_metadata.to_dict(),
    }


def render_quality_report_markdown(report: dict[str, Any]) -> str:
    """Render a quality report dictionary into a clean Markdown document."""
    lines: list[str] = [
        f"# Data Quality Report — `{report['dataset_name']}`",
        "",
        f"- **Mode:** `{report['mode']}`",
        f"- **Source file:** `{report['source_file']}`",
        f"- **Processed at (UTC):** `{report['processed_at']}`",
        f"- **Pandera schema passed:** `{report['schema_validation_passed']}`",
        "",
        "## 1. Summary Metrics",
        "",
        "| Metric | Value |",
        "|---|---|",
        f"| Total records | {report['total_records']} |",
        f"| Valid records | {report['valid_records']} |",
        f"| Rejected records | {report['rejected_records']} |",
        f"| Duplicate primary keys | {report['duplicate_records']} |",
        f"| Pass rate (%) | {report['pass_rate_pct']}% |",
        "",
        "## 2. Column Completeness & Missing Values",
        "",
        "| Column | Missing Count | Missing (%) | Completeness (%) |",
        "|---|---:|---:|---:|",
    ]

    for col, stats in report["missing_values"].items():
        completeness = report["column_completeness"].get(col, 0.0)
        lines.append(
            f"| `{col}` | {stats['missing_count']} | {stats['missing_pct']}% | {completeness}% |"
        )

    lines.extend(["", "## 3. Validation Errors", ""])
    if report["validation_errors"]:
        lines.extend(["| Error Category | Count |", "|---|---:|"])
        for err_name, count in sorted(
            report["validation_errors"].items(), key=lambda item: (-item[1], item[0])
        ):
            lines.append(f"| {err_name} | {count} |")
    else:
        lines.append("No row-level validation errors detected.")

    if report["schema_errors"]:
        lines.extend(["", "### Pandera Schema Errors", ""])
        for err in report["schema_errors"]:
            lines.append(f"- {err}")

    lines.extend(["", "## 4. Source Coverage (Valid Records)", ""])
    coverage = report["source_coverage"]
    lines.append(f"- **Unique sources:** {coverage['unique_sources']}")
    if coverage["by_source_type"]:
        lines.extend(["", "| Source Type | Valid Records |", "|---|---:|"])
        for src_type, count in coverage["by_source_type"].items():
            lines.append(f"| `{src_type}` | {count} |")
    else:
        lines.append("- No valid source records available.")

    lines.append("")
    return "\n".join(lines)


def export_quality_report(
    report: dict[str, Any],
    output_dir: Path,
    filename_prefix: str = "",
) -> tuple[Path, Path]:
    """Export quality report to both JSON and Markdown files.

    Returns:
        Tuple of (json_path, markdown_path).
    """
    out_dir = Path(output_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    stem = f"{filename_prefix}{report['dataset_name']}_quality_report"
    json_path = out_dir / f"{stem}.json"
    md_path = out_dir / f"{stem}.md"

    json_path.write_text(
        json.dumps(report, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )
    md_path.write_text(
        render_quality_report_markdown(report),
        encoding="utf-8",
    )
    return json_path, md_path
