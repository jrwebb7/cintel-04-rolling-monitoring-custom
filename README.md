# cintel-04-rolling-monitoring-custom

Author: James Webb (`jrwebb7`)

Updated: 2026-11

## Project Overview

I plan to use simulated fellowship onboarding data to track tasks due,
tasks completed on time, and tasks still open at the end of each workday.
I'll compare three- and five-workday rolling averages to see how quickly
each one picks up a growing backlog.

[Project documentation](https://jrwebb7.github.io/cintel-04-rolling-monitoring-custom/)

## Run the Starter Example

```bash
uv sync
uv run python -m cintel.rolling_monitor
uv run pytest
```

The starter pipeline reads 60 observations at five-minute intervals and
writes the original values and rolling means to `artifacts/rolling_metrics.csv`.
With the original three-observation window, the first two rolling rows are
blank. At 11:15, the rolling means reached 226.67 requests, 11.00 errors, and
7,600.00 ms of total latency per observation. The raw request count peaked one
observation earlier, at 235 requests at 11:10.

## Developer Tools

The project uses Polars for data analysis, marimo for the interactive app,
uv for dependency management, prek for Git hooks, and pytest for tests.

## Template Credit

[Denise Case's rolling monitoring template](https://github.com/denisecase/cintel-04-rolling-monitoring)
