"""Compare rolling windows for simulated fellowship onboarding.

Author: James Webb (jrwebb7)
Date: 2026-11

Run from the repository root with uv run python -m cintel.onboarding_monitor.
"""

from pathlib import Path
from typing import Final

from matplotlib.dates import DateFormatter
from matplotlib.figure import Figure
import polars as pl

DATA_FILE: Final = Path("data/fellowship_onboarding.csv")
ARTIFACTS_DIR: Final = Path("artifacts")
WINDOW_SIZES: Final = (3, 5)
BACKLOG_THRESHOLD: Final = 8


def compute_onboarding_metrics(
    daily: pl.DataFrame, threshold: int = BACKLOG_THRESHOLD
) -> pl.DataFrame:
    """Add end-of-day backlog, missed due-date rates, and rolling flags."""
    missed_due = pl.col("tasks_due") - pl.col("tasks_completed_on_time")
    metrics = daily.sort("workday").with_columns(
        (missed_due - pl.col("overdue_tasks_closed")).cum_sum().alias("open_tasks"),
        pl.when(pl.col("tasks_due") > 0)
        .then(missed_due / pl.col("tasks_due"))
        .alias("missed_due_rate"),
    )

    for window in WINDOW_SIZES:
        backlog_mean = pl.col("open_tasks").rolling_mean(window)
        metrics = metrics.with_columns(
            backlog_mean.alias(f"open_tasks_mean_{window}d"),
            pl.col("missed_due_rate")
            .rolling_mean(window)
            .alias(f"missed_due_rate_mean_{window}d"),
            (backlog_mean > threshold).alias(f"above_threshold_{window}d"),
        )

    return metrics


def plot_backlog(metrics: pl.DataFrame, threshold: int = BACKLOG_THRESHOLD) -> Figure:
    """Draw daily open tasks, both rolling averages, and the review threshold."""
    dates = metrics["workday"].to_list()
    figure = Figure(figsize=(10, 5), layout="constrained")
    ax = figure.subplots()
    ax.plot(
        dates,
        metrics["open_tasks"].to_list(),
        label="Daily backlog",
        color="#596a7b",
        linewidth=1.3,
        marker="o",
        markersize=3.5,
        alpha=0.85,
    )
    for window, color in zip(WINDOW_SIZES, ("#007c82", "#6542a6"), strict=True):
        ax.plot(
            dates,
            metrics[f"open_tasks_mean_{window}d"].to_list(),
            label=f"{window}-workday average",
            color=color,
            linestyle="-" if window == 3 else "--",
            linewidth=2.5,
        )
    ax.axhline(
        threshold,
        color="#a44c09",
        label=f"Review threshold ({threshold})",
        linestyle=":",
        linewidth=1.8,
    )
    ax.set_title("Fellowship onboarding backlog", loc="left", fontsize=18, pad=15)
    ax.set_ylabel("Open tasks", labelpad=8)
    ax.set_xlabel("Simulated workday", labelpad=9)
    ax.set_xticks(dates[:: max(1, len(dates) // 5)])
    ax.xaxis.set_major_formatter(DateFormatter("%b %d"))
    ax.set_ylim(bottom=0)
    ax.margins(y=0.13)
    ax.spines[["top", "right"]].set_visible(False)
    ax.set_axisbelow(True)
    ax.grid(axis="y", color="#dce4eb")
    ax.legend(loc="upper left", ncols=2, frameon=False, labelcolor="#263748")
    return figure


def main() -> None:
    """Run the analysis and save the CSV and PNG evidence."""
    daily = pl.read_csv(DATA_FILE, try_parse_dates=True)
    metrics = compute_onboarding_metrics(daily)
    ARTIFACTS_DIR.mkdir(parents=True, exist_ok=True)

    csv_path = ARTIFACTS_DIR / "onboarding_rolling_metrics.csv"
    chart_path = ARTIFACTS_DIR / "onboarding_backlog.png"
    metrics.write_csv(csv_path)
    plot_backlog(metrics).savefig(chart_path, dpi=150)

    print(f"Analyzed {metrics.height} simulated workdays.")
    print(f"Results saved to {csv_path} and {chart_path}.")


if __name__ == "__main__":
    main()
