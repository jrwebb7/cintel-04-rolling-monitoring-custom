"""Verification for the starter and fellowship onboarding pipelines.

Author (custom project): James Webb (jrwebb7)
Date: 2026-11

WHY: Professional Python projects include tests to verify that code runs
     correctly and to catch problems early when changes are made.
     Running tests is part of the standard workflow in every module.

"""

from datetime import date
from pathlib import Path

import polars as pl
import pytest

from cintel.onboarding_monitor import compute_onboarding_metrics


def test_app_runs() -> None:
    """Confirm the example module runs without error."""
    from cintel.rolling_monitor import main

    main()


def test_onboarding_windows_capture_backlog_growth() -> None:
    """Check reconciliation, full windows, and the first review dates."""
    source = Path(__file__).resolve().parents[1] / "data" / "fellowship_onboarding.csv"
    daily = pl.read_csv(source, try_parse_dates=True).reverse()
    metrics = compute_onboarding_metrics(daily)

    assert metrics.height == 20
    assert metrics["workday"].is_sorted()
    assert metrics["open_tasks"].max() == 17
    assert metrics["open_tasks"][-1] == 3
    assert metrics["open_tasks_mean_3d"].null_count() == 2
    assert metrics["open_tasks_mean_5d"].null_count() == 4

    first_3d = metrics.filter(pl.col("above_threshold_3d")).row(0, named=True)
    first_5d = metrics.filter(pl.col("above_threshold_5d")).row(0, named=True)
    assert first_3d["workday"] == date(2026, 8, 19)
    assert first_3d["open_tasks_mean_3d"] == pytest.approx(9.0)
    assert first_5d["workday"] == date(2026, 8, 20)
    assert first_5d["open_tasks_mean_5d"] == pytest.approx(9.4)
