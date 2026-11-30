"""Interactive fellowship onboarding monitor.

Author: James Webb (jrwebb7)
Date: 2026-11

Run from the repository root with uv run marimo run src/cintel/app.py.
"""

import marimo

__generated_with = "0.25.2"
app = marimo.App(width="medium")


@app.cell
def _():
    import marimo as mo
    import polars as pl

    from cintel.onboarding_monitor import (
        BACKLOG_THRESHOLD,
        DATA_FILE,
        compute_onboarding_metrics,
        plot_backlog,
    )

    daily = pl.read_csv(DATA_FILE, try_parse_dates=True)
    return BACKLOG_THRESHOLD, compute_onboarding_metrics, daily, mo, plot_backlog


@app.cell
def _(BACKLOG_THRESHOLD, mo):
    intro = mo.md("""
    # Fellowship onboarding backlog

    Compare trailing averages across three and five simulated workdays.
    A window signals review when its average exceeds the threshold.
    """)
    threshold = mo.ui.slider(1, 20, value=BACKLOG_THRESHOLD, label="Review threshold")
    mo.vstack([intro, threshold])
    return (threshold,)


@app.cell
def _(compute_onboarding_metrics, daily, mo, plot_backlog, threshold):
    metrics = compute_onboarding_metrics(daily, threshold.value)
    mo.vstack([plot_backlog(metrics, threshold.value), mo.ui.table(metrics)])


if __name__ == "__main__":
    app.run()
