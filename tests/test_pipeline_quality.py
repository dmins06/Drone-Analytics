"""Integration tests for end-to-end pipeline execution and quality reporting."""

from __future__ import annotations

import json
from pathlib import Path

import pandas as pd
import pytest

from src.config import PROCESSED_DATA_DIR, SAMPLE_DATA_DIR
from src.pipeline import main, run_dataset_pipeline, run_pipeline


def test_pipeline_sample_mode_end_to_end_and_parquet(tmp_path: Path) -> None:
    """Run full pipeline in sample mode and verify CSV, Parquet, and QA reports."""
    out_dir = tmp_path / "sample_out"
    interim_dir = tmp_path / "interim"
    reports_dir = tmp_path / "reports"

    summaries = run_pipeline(
        input_dir=SAMPLE_DATA_DIR,
        output_dir=out_dir,
        interim_dir=interim_dir,
        reports_dir=reports_dir,
        sample_mode=True,
        export_parquet=True,
    )

    assert len(summaries) == 3
    for summary in summaries:
        assert summary.status == "success"
        assert summary.total_records == 5
        assert summary.valid_records == 5
        assert summary.rejected_records == 0
        assert summary.output_csv is not None and summary.output_csv.exists()
        assert summary.output_parquet is not None and summary.output_parquet.exists()
        assert summary.report_json is not None and summary.report_json.exists()
        assert summary.report_md is not None and summary.report_md.exists()

        # Verify JSON report schema
        report_data = json.loads(summary.report_json.read_text(encoding="utf-8"))
        assert report_data["total_records"] == 5
        assert report_data["valid_records"] == 5
        assert report_data["schema_validation_passed"] is True
        assert "column_completeness" in report_data
        assert "missing_values" in report_data
        assert "source_coverage" in report_data
        assert "processed_at" in report_data

        # Verify Markdown report rendered
        md_text = summary.report_md.read_text(encoding="utf-8")
        assert "# Data Quality Report" in md_text
        assert "Column Completeness" in md_text

    # Market forecast separation artifacts created in interim_dir
    assert (interim_dir / "sample_market_historical.csv").exists()
    assert (interim_dir / "sample_market_forecast.csv").exists()

    hist = pd.read_csv(interim_dir / "sample_market_historical.csv")
    fc = pd.read_csv(interim_dir / "sample_market_forecast.csv")
    assert len(hist) == 3
    assert len(fc) == 2


def test_sample_mode_refuses_writing_to_production_processed_dir(tmp_path: Path) -> None:
    """Safety guard: sample mode must refuse to overwrite data/processed."""
    with pytest.raises(ValueError, match="Refusing to write synthetic sample outputs"):
        run_dataset_pipeline(
            dataset_name="applications",
            input_file=SAMPLE_DATA_DIR / "applications_sample.csv",
            output_dir=PROCESSED_DATA_DIR,
            interim_dir=tmp_path / "interim",
            reports_dir=tmp_path / "reports",
            sample_mode=True,
        )


def test_cli_reports_missing_raw_datasets_cleanly(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    """CLI must return exit code 1 and clear instructions when raw datasets are missing."""
    exit_code = main(
        [
            "--input-dir",
            str(tmp_path / "empty_raw"),
            "--output-dir",
            str(tmp_path / "out"),
            "--interim-dir",
            str(tmp_path / "interim"),
            "--reports-dir",
            str(tmp_path / "reports"),
        ]
    )
    captured = capsys.readouterr()

    assert exit_code == 1
    assert "ACTION REQUIRED" in captured.out
    assert "--sample" in captured.out
