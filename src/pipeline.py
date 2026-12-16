"""End-to-end modular ETL pipeline and CLI for Drone Analytics (P05)."""

from __future__ import annotations

import argparse
import logging
import sys
from collections import defaultdict
from dataclasses import dataclass
from pathlib import Path

from src.cleaning import clean_dataset
from src.config import (
    DATASET_FILENAMES,
    DATASET_NAMES,
    INTERIM_DATA_DIR,
    PROCESSED_DATA_DIR,
    QUALITY_REPORTS_DIR,
    RAW_DATA_DIR,
    SAMPLE_DATA_DIR,
    SAMPLE_FILENAMES,
)
from src.ingestion import DatasetNotFoundError, load_csv
from src.quality_report import build_quality_report, export_quality_report
from src.transformation import (
    add_provenance_columns,
    normalize_performance_units,
    separate_market_forecasts,
)
from src.validation import validate_dataset

LOGGER = logging.getLogger("drone_analytics.pipeline")


@dataclass
class DatasetRunSummary:
    """Execution summary for a single dataset processed by the pipeline."""

    dataset_name: str
    status: str
    total_records: int
    valid_records: int
    rejected_records: int
    output_csv: Path | None
    output_parquet: Path | None
    rejected_csv: Path | None
    report_json: Path | None
    report_md: Path | None
    message: str = ""


def _resolve_is_production_output(output_dir: Path) -> bool:
    """Return True if output_dir points to the canonical data/processed directory."""
    try:
        return output_dir.resolve() == PROCESSED_DATA_DIR.resolve()
    except OSError:
        return False


def run_dataset_pipeline(
    dataset_name: str,
    input_file: Path,
    output_dir: Path,
    interim_dir: Path,
    reports_dir: Path,
    sample_mode: bool = False,
    export_parquet: bool = False,
) -> DatasetRunSummary:
    """Run Extract -> Clean -> Transform -> Validate -> Load -> QA Report for one dataset."""
    if sample_mode and _resolve_is_production_output(output_dir):
        raise ValueError(
            "Refusing to write synthetic sample outputs into 'data/processed'. "
            "Use a separate output directory (e.g., 'data/interim/sample_processed') for sample mode."
        )

    # 1. Extract
    raw_df, metadata = load_csv(input_file, dataset_name)

    # 2. Pre-cleaning unit normalization for performance dataset
    prior_errors: dict[int, list[str]] = defaultdict(list)
    working_df = raw_df
    if dataset_name == "performance":
        working_df, unit_errors = normalize_performance_units(working_df)
        for idx, errs in unit_errors.items():
            prior_errors[idx].extend(errs)

    # 3. Clean & standardize
    cleaned_df, parse_errors = clean_dataset(working_df, dataset_name)
    for idx, errs in parse_errors.items():
        prior_errors[idx].extend(errs)

    # 4. Preserve provenance
    cleaned_df = add_provenance_columns(cleaned_df, is_sample=sample_mode)

    # 5. Validate
    validation_result = validate_dataset(
        cleaned_df,
        dataset_name=dataset_name,
        prior_errors=dict(prior_errors),
        allow_synthetic=sample_mode,
    )

    # 6. Load outputs
    output_dir.mkdir(parents=True, exist_ok=True)
    interim_dir.mkdir(parents=True, exist_ok=True)
    reports_dir.mkdir(parents=True, exist_ok=True)

    prefix = "sample_" if sample_mode else ""
    output_csv = output_dir / f"{dataset_name}.csv"
    validation_result.valid_df.to_csv(output_csv, index=False, encoding="utf-8")

    output_parquet: Path | None = None
    if export_parquet:
        output_parquet = output_dir / f"{dataset_name}.parquet"
        validation_result.valid_df.to_parquet(output_parquet, index=False)

    # Separate historical vs forecast market views as helper outputs
    if dataset_name == "market" and not validation_result.valid_df.empty:
        historical_df, forecast_df = separate_market_forecasts(validation_result.valid_df)
        historical_df.to_csv(
            interim_dir / f"{prefix}market_historical.csv",
            index=False,
            encoding="utf-8",
        )
        forecast_df.to_csv(
            interim_dir / f"{prefix}market_forecast.csv",
            index=False,
            encoding="utf-8",
        )

    rejected_csv: Path | None = None
    if not validation_result.rejected_df.empty:
        rejected_csv = interim_dir / f"{prefix}rejected_{dataset_name}.csv"
        validation_result.rejected_df.to_csv(rejected_csv, index=False, encoding="utf-8")

    # 7. Quality report
    mode_label = "sample" if sample_mode else "production"
    report = build_quality_report(
        cleaned_df=cleaned_df,
        validation_result=validation_result,
        ingestion_metadata=metadata,
        mode=mode_label,
    )
    report_json, report_md = export_quality_report(
        report=report,
        output_dir=reports_dir,
        filename_prefix=prefix,
    )

    return DatasetRunSummary(
        dataset_name=dataset_name,
        status="success",
        total_records=len(cleaned_df),
        valid_records=len(validation_result.valid_df),
        rejected_records=len(validation_result.rejected_df),
        output_csv=output_csv,
        output_parquet=output_parquet,
        rejected_csv=rejected_csv,
        report_json=report_json,
        report_md=report_md,
    )


def run_pipeline(
    input_dir: Path,
    output_dir: Path,
    interim_dir: Path = INTERIM_DATA_DIR,
    reports_dir: Path = QUALITY_REPORTS_DIR,
    datasets: tuple[str, ...] = DATASET_NAMES,
    sample_mode: bool = False,
    export_parquet: bool = False,
) -> list[DatasetRunSummary]:
    """Execute the ETL pipeline across all requested datasets."""
    filename_map = SAMPLE_FILENAMES if sample_mode else DATASET_FILENAMES
    summaries: list[DatasetRunSummary] = []

    for dataset_name in datasets:
        if dataset_name not in DATASET_NAMES:
            raise ValueError(
                f"Unknown dataset '{dataset_name}'. Valid choices: {DATASET_NAMES}"
            )
        input_file = Path(input_dir) / filename_map[dataset_name]
        try:
            summary = run_dataset_pipeline(
                dataset_name=dataset_name,
                input_file=input_file,
                output_dir=Path(output_dir),
                interim_dir=Path(interim_dir),
                reports_dir=Path(reports_dir),
                sample_mode=sample_mode,
                export_parquet=export_parquet,
            )
            LOGGER.info(
                "[%s] Processed %d records (%d valid, %d rejected) -> %s",
                dataset_name,
                summary.total_records,
                summary.valid_records,
                summary.rejected_records,
                summary.output_csv,
            )
        except DatasetNotFoundError as exc:
            LOGGER.warning("[%s] %s", dataset_name, exc)
            summary = DatasetRunSummary(
                dataset_name=dataset_name,
                status="missing_input",
                total_records=0,
                valid_records=0,
                rejected_records=0,
                output_csv=None,
                output_parquet=None,
                rejected_csv=None,
                report_json=None,
                report_md=None,
                message=str(exc),
            )
        summaries.append(summary)

    return summaries


def build_arg_parser() -> argparse.ArgumentParser:
    """Create the command-line argument parser for the ETL pipeline."""
    parser = argparse.ArgumentParser(
        prog="python -m src.pipeline",
        description="Drone Analytics (P05) modular ETL and data quality pipeline.",
    )
    parser.add_argument(
        "--input-dir",
        type=Path,
        default=RAW_DATA_DIR,
        help="Directory containing input CSV files (default: data/raw).",
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=PROCESSED_DATA_DIR,
        help="Directory for validated output datasets (default: data/processed).",
    )
    parser.add_argument(
        "--interim-dir",
        type=Path,
        default=INTERIM_DATA_DIR,
        help="Directory for rejected records and interim artifacts (default: data/interim).",
    )
    parser.add_argument(
        "--reports-dir",
        type=Path,
        default=QUALITY_REPORTS_DIR,
        help="Directory for JSON/Markdown quality reports (default: reports/quality).",
    )
    parser.add_argument(
        "--datasets",
        nargs="+",
        choices=list(DATASET_NAMES),
        default=list(DATASET_NAMES),
        help="Subset of datasets to process (default: all three).",
    )
    parser.add_argument(
        "--sample",
        action="store_true",
        help=(
            "Run in explicit synthetic sample mode using data/sample/ "
            "(writes outputs to data/interim/sample_processed, never data/processed)."
        ),
    )
    parser.add_argument(
        "--parquet",
        action="store_true",
        help="Also export validated datasets in Parquet format.",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    """CLI entrypoint returning exit code 0 on success or 1 if inputs are missing."""
    logging.basicConfig(
        level=logging.INFO,
        format="%(levelname)s | %(name)s | %(message)s",
    )
    parser = build_arg_parser()
    args = parser.parse_args(argv)

    input_dir: Path = args.input_dir
    output_dir: Path = args.output_dir

    if args.sample:
        if input_dir == RAW_DATA_DIR:
            input_dir = SAMPLE_DATA_DIR
        if output_dir == PROCESSED_DATA_DIR:
            output_dir = args.interim_dir / "sample_processed"
        LOGGER.info(
            "Running in SYNTHETIC SAMPLE mode (input=%s, output=%s). "
            "Production outputs in data/processed will NOT be modified.",
            input_dir,
            output_dir,
        )

    summaries = run_pipeline(
        input_dir=input_dir,
        output_dir=output_dir,
        interim_dir=args.interim_dir,
        reports_dir=args.reports_dir,
        datasets=tuple(args.datasets),
        sample_mode=args.sample,
        export_parquet=args.parquet,
    )

    missing = [s for s in summaries if s.status == "missing_input"]
    if missing:
        print("\n[ACTION REQUIRED] One or more input datasets have not been delivered yet:")
        for item in missing:
            print(f"  - {item.dataset_name}: {item.message}")
        print(
            "\nTip: To test the pipeline with synthetic fixtures, run:\n"
            "  python -m src.pipeline --sample"
        )
        return 1

    print("\nPipeline completed successfully:")
    for item in summaries:
        print(
            f"  - {item.dataset_name}: total={item.total_records}, "
            f"valid={item.valid_records}, rejected={item.rejected_records} "
            f"-> {item.output_csv}"
        )
    return 0


if __name__ == "__main__":
    sys.exit(main())
