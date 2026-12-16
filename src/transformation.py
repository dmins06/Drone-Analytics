"""Data transformation utilities: unit conversion, duplicate detection, and forecast separation."""

from __future__ import annotations

import re
from collections import defaultdict
from typing import Any

import pandas as pd

from src.config import DISTANCE_TO_KM, PRIMARY_KEYS, TIME_TO_MIN, WEIGHT_TO_KG

UNIT_VALUE_RE = re.compile(r"^\s*([+-]?\d+(?:\.\d+)?)\s*([a-zA-Z]+)\s*$")

PERFORMANCE_UNIT_MAP: dict[str, tuple[dict[str, float], str]] = {
    "payload_kg": (WEIGHT_TO_KG, "kg"),
    "flight_range_km": (DISTANCE_TO_KM, "km"),
    "flight_duration_min": (TIME_TO_MIN, "min"),
    "delivery_time_min": (TIME_TO_MIN, "min"),
}


def normalize_performance_units(
    df: pd.DataFrame,
) -> tuple[pd.DataFrame, dict[int, list[str]]]:
    """Convert unit-suffixed performance measurements into canonical units (kg, km, min).

    Examples:
        - '22 lb' in `payload_kg` -> converted to kg and documented in `notes`.
        - '10 mi' in `flight_range_km` -> converted to km and documented in `notes`.
        - '1.5 hr' in `flight_duration_min` -> converted to min and documented in `notes`.

    Unrecognized unit suffixes are recorded as validation errors rather than silently dropped.
    """
    result = df.copy()
    unit_errors: dict[int, list[str]] = defaultdict(list)

    for col, (factor_map, canonical_unit) in PERFORMANCE_UNIT_MAP.items():
        if col not in result.columns:
            continue

        for idx, raw_val in result[col].items():
            if raw_val is None or pd.isna(raw_val):
                continue
            text = str(raw_val).strip()
            match = UNIT_VALUE_RE.match(text)
            if not match:
                continue

            number_str, unit_token = match.groups()
            unit_key = unit_token.lower()
            if unit_key not in factor_map:
                unit_errors[idx].append(
                    f"Inconsistent or unsupported unit '{unit_token}' in '{col}' (expected '{canonical_unit}')"
                )
                continue

            converted = round(float(number_str) * factor_map[unit_key], 6)
            result.at[idx, col] = str(converted)

            if unit_key != canonical_unit and "notes" in result.columns:
                note_entry = f"Converted {col} from '{text}' to {converted} {canonical_unit}"
                existing_note = result.at[idx, "notes"]
                if existing_note is None or pd.isna(existing_note) or str(existing_note).strip() == "":
                    result.at[idx, "notes"] = note_entry
                else:
                    result.at[idx, "notes"] = f"{existing_note}; {note_entry}"

    return result, dict(unit_errors)


def detect_duplicates(df: pd.DataFrame, dataset_name: str) -> pd.Series:
    """Return a boolean mask marking duplicate primary key rows (keeping the first occurrence)."""
    pk = PRIMARY_KEYS[dataset_name]
    if pk not in df.columns:
        return pd.Series(False, index=df.index, dtype=bool)

    non_null_mask = df[pk].notna() & (df[pk].astype(str).str.strip() != "")
    duplicated = pd.Series(False, index=df.index, dtype=bool)
    duplicated.loc[non_null_mask] = df.loc[non_null_mask, pk].duplicated(keep="first")
    return duplicated


def separate_market_forecasts(
    df: pd.DataFrame,
) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Split a validated market DataFrame into (historical_df, forecast_df)."""
    if "is_forecast" not in df.columns:
        raise ValueError("Market dataset must contain the 'is_forecast' column.")

    is_fc = df["is_forecast"].fillna(False).astype(bool)
    historical_df = df.loc[~is_fc].copy().reset_index(drop=True)
    forecast_df = df.loc[is_fc].copy().reset_index(drop=True)
    return historical_df, forecast_df


def add_provenance_columns(
    df: pd.DataFrame,
    is_sample: bool = False,
) -> pd.DataFrame:
    """Preserve data provenance; never mix synthetic sample markers with production data."""
    result = df.copy()
    if is_sample and "notes" in result.columns:
        def _ensure_synthetic_label(val: Any) -> str:
            text = "" if val is None or pd.isna(val) else str(val).strip()
            if "SYNTHETIC" not in text.upper():
                return f"SYNTHETIC TEST DATA; {text}" if text else "SYNTHETIC TEST DATA"
            return text

        result["notes"] = result["notes"].map(_ensure_synthetic_label)
    return result
