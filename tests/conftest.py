"""Clearly labeled synthetic fixtures for pytest unit and integration tests."""

from __future__ import annotations

import pandas as pd
import pytest


@pytest.fixture
def synthetic_applications_df() -> pd.DataFrame:
    """Return a valid synthetic Applications DataFrame (NOT real research data)."""
    return pd.DataFrame(
        [
            {
                "project_id": "SYNTH-APP-101",
                "project_name": "Synthetic Cargo Delivery Test",
                "application_type": "Cargo and Delivery",
                "country": "USA",
                "country_code": "",
                "region": "",
                "location": "  Austin, TX  ",
                "latitude": "30.2672",
                "longitude": "-97.7431",
                "year": "2024",
                "year_type": "pilot_start_year",
                "organization": "Synthetic Logistics Org",
                "project_status": "Trial",
                "source_name": "SYNTHETIC FIXTURE",
                "source_url": "https://example.org/synth/app-101",
                "source_type": "synthetic_test",
                "accessed_at": "2026-12-15",
                "notes": "SYNTHETIC TEST DATA",
            },
            {
                "project_id": "SYNTH-APP-102",
                "project_name": "Synthetic Traffic Monitoring Test",
                "application_type": "traffic",
                "country": "Viet Nam",
                "country_code": "vn",
                "region": "",
                "location": "Hanoi",
                "latitude": "",
                "longitude": "",
                "year": "2025",
                "year_type": "launch_year",
                "organization": "Synthetic Mobility Lab",
                "project_status": "active",
                "source_name": "SYNTHETIC FIXTURE",
                "source_url": "https://example.org/synth/app-102",
                "source_type": "synthetic_test",
                "accessed_at": "2026-12-15",
                "notes": "SYNTHETIC TEST DATA",
            },
        ]
    )


@pytest.fixture
def synthetic_performance_df() -> pd.DataFrame:
    """Return a valid synthetic Performance DataFrame (NOT real research data)."""
    return pd.DataFrame(
        [
            {
                "measurement_id": "SYNTH-PERF-101",
                "drone_model": "Synthetic Lift-30",
                "manufacturer": "Synthetic Aero",
                "application_type": "cargo",
                "payload_kg": "22 lb",
                "flight_range_km": "10 mi",
                "flight_duration_min": "0.5 hr",
                "delivery_time_min": "",
                "operating_cost": "15.0",
                "currency": "usd",
                "cost_basis": "per_delivery",
                "measurement_type": "datasheet",
                "measurement_context": "SYNTHETIC: Full payload",
                "measurement_year": "2024",
                "source_name": "SYNTHETIC FIXTURE",
                "source_url": "https://example.org/synth/perf-101",
                "source_type": "synthetic_test",
                "accessed_at": "2026-12-15",
                "notes": "SYNTHETIC TEST DATA",
            },
            {
                "measurement_id": "SYNTH-PERF-102",
                "drone_model": "Synthetic Scout-5",
                "manufacturer": "Synthetic Vision",
                "application_type": "traffic",
                "payload_kg": "",
                "flight_range_km": "8.5",
                "flight_duration_min": "35",
                "delivery_time_min": "",
                "operating_cost": "",
                "currency": "",
                "cost_basis": "",
                "measurement_type": "field_observation",
                "measurement_context": "SYNTHETIC: Urban corridor",
                "measurement_year": "2025",
                "source_name": "SYNTHETIC FIXTURE",
                "source_url": "https://example.org/synth/perf-102",
                "source_type": "synthetic_test",
                "accessed_at": "2026-12-15",
                "notes": "SYNTHETIC TEST DATA",
            },
        ]
    )


@pytest.fixture
def synthetic_market_df() -> pd.DataFrame:
    """Return a valid synthetic Market DataFrame with historical and forecast rows."""
    return pd.DataFrame(
        [
            {
                "market_record_id": "SYNTH-MKT-101",
                "year": "2023",
                "country_or_region": "Global",
                "market_segment": "Drone Logistics",
                "market_size": "1500.0",
                "revenue": "1100.0",
                "currency": "USD",
                "value_unit": "million",
                "growth_rate": "18.2",
                "growth_type": "YoY",
                "growth_period_start": "2022",
                "growth_period_end": "2023",
                "is_forecast": "false",
                "forecast_base_year": "",
                "source_name": "SYNTHETIC FIXTURE",
                "source_url": "https://example.org/synth/mkt-101",
                "source_type": "synthetic_test",
                "accessed_at": "2026-12-15",
                "notes": "SYNTHETIC TEST DATA",
            },
            {
                "market_record_id": "SYNTH-MKT-102",
                "year": "2028",
                "country_or_region": "USA",
                "market_segment": "drone_logistics",
                "market_size": "3200.0",
                "revenue": "",
                "currency": "usd",
                "value_unit": "million",
                "growth_rate": "21.5",
                "growth_type": "cagr",
                "growth_period_start": "2024",
                "growth_period_end": "2028",
                "is_forecast": "true",
                "forecast_base_year": "2024",
                "source_name": "SYNTHETIC FIXTURE",
                "source_url": "https://example.org/synth/mkt-102",
                "source_type": "synthetic_test",
                "accessed_at": "2026-12-15",
                "notes": "SYNTHETIC TEST DATA",
            },
        ]
    )
