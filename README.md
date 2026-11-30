# Fellowship Onboarding Backlog Monitor

James Webb (`jrwebb7`) · 2026-11

When onboarding deadlines bunch up, an unusually busy day and a growing
backlog can look similar. This project uses 20 simulated workdays to compare
how quickly three- and five-workday rolling averages flag a backlog.

At a review threshold of eight open tasks, the three-workday average flagged
sustained growth on August 19, one workday before the five-workday average.
Both averages stayed below the threshold during an isolated spike on August 11.

![Line chart comparing the daily backlog, two rolling averages, and the threshold of eight open tasks](docs/images/onboarding_backlog.png)

## Quick start

Install Git and [uv](https://docs.astral.sh/uv/getting-started/installation/).
Run these commands from a terminal.

```bash
git clone https://github.com/jrwebb7/cintel-04-rolling-monitoring-custom.git
cd cintel-04-rolling-monitoring-custom
uv python install 3.14
uv sync --locked
uv run --locked python -m cintel.onboarding_monitor
```

The pipeline sorts the workdays, calculates the end-of-day backlog and
missed due-date rate, then compares trailing averages. It writes
`artifacts/onboarding_rolling_metrics.csv` and `artifacts/onboarding_backlog.png`.

To change the review threshold and explore the chart and data locally, run
`uv run --locked marimo run src/cintel/app.py`. Press Ctrl+C to stop the app.

To run the checks and build the documentation locally, use these commands.

```bash
uv run --locked python -m pytest
uv run --locked python -m zensical build
uvx prek run --all-files
```

## Window size experiment

I first ran the template's system metrics pipeline with the original
three-observation window. It processed 60 five-minute observations and
wrote rolling averages for requests, errors, and total latency. The raw
request count peaked at 235 at 11:10. The three-observation rolling
request average peaked at 226.67 at 11:15.

For the controlled experiment I changed the window from three to five
observations. I expected the longer window to require two more rows
before producing an average and to smooth the request spike more heavily.

| Window | First rolling result | Peak rolling requests |
| --- | --- | --- |
| 3 observations | 08:10, after 2 blank rows | 226.67 at 11:15 |
| 5 observations | 08:20, after 4 blank rows | 214.00 at 11:20 |

The longer window reduced the peak and shifted it one five-minute interval
later. The original measurements and 60-row count matched across both runs.
You can rerun the five-observation version with
`uv run --locked python -m cintel.rolling_monitor`. It writes
`artifacts/rolling_metrics.csv`.

- [Baseline commit](https://github.com/jrwebb7/cintel-04-rolling-monitoring-custom/commit/01b30300df69d841794eec74bcd977d229b8eb98)
- [Five-observation experiment commit](https://github.com/jrwebb7/cintel-04-rolling-monitoring-custom/commit/fff32ee1fc7b80f78dfecb6ee18c2940d8f61e9b)

## Project links

- [Published methods, results, and interpretation](https://jrwebb7.github.io/cintel-04-rolling-monitoring-custom/)
- [Simulated input and definitions](docs/data-card.md)
- [Rolling metrics CSV](docs/results/onboarding_rolling_metrics.csv)
- [Denise Case's rolling monitoring template](https://github.com/denisecase/cintel-04-rolling-monitoring)
- [AI use](AI_USE.md)
