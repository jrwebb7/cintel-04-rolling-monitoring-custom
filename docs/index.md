# Fellowship Onboarding Backlog Monitor

James Webb (`jrwebb7`) · 2026-11

When several fellowship onboarding tasks are due close together, I want to
know how quickly a rolling average would flag a backlog that is still
growing. In this simulation, the three-workday average crossed the review
threshold one workday before the five-workday average. Both averages stayed
below the threshold during a separate one-day spike.

![Line chart showing daily open tasks, the three- and five-workday rolling averages, and a horizontal threshold at eight open tasks](images/onboarding_backlog.png)

## Data and methods

The input covers 20 simulated workdays from August 3 to 28, 2026. Each row
contains the number of tasks due, how many of those tasks were completed on
time, and how many older overdue tasks were closed. The counts describe a
fictional onboarding queue. [Data card and source CSV](data-card.md)

Polars sorts the observations by workday. The backlog starts at zero.
Each day adds the tasks that missed their deadline and subtracts the older
overdue tasks that were closed. The missed due-date rate divides that day's
number of missed tasks by the number due. It adapts the starter's
reliability question to onboarding deadlines.

Each trailing average uses the current workday and the previous two or
four workdays. The first two or four backlog averages are blank while
their windows fill. A rolling rate averages the individual daily rates,
giving every day equal weight. A rolling backlog above eight open tasks
flags that window for review. Eight is an illustrative threshold.

## Starter experiment

Using the same system metrics input from the course example, increasing
the window from three to five observations lowered the rolling request
peak from 226.67 to 214.00 and moved it from 11:15 to 11:20. The first
rolling result moved from 08:10 to 08:20. [Experiment and reproduction commands](https://github.com/jrwebb7/cintel-04-rolling-monitoring-custom/blob/main/README.md#window-size-experiment)

## Results

| Workday | Daily backlog | 3-workday average | 5-workday average |
| --- | ---: | ---: | ---: |
| Aug 11 | 10 | 6.00 | 4.60 |
| Aug 19 | 12 | **9.00** | 7.20 |
| Aug 20 | 15 | 12.00 | **9.40** |
| Aug 21 | **17** | 14.67 | 11.80 |
| Aug 27 | 5 | 7.33 | 10.40 |
| Aug 28 | 3 | 5.00 | 7.60 |

The daily backlog reached 10 on August 11 and fell to three the next
workday. Both rolling windows stayed below eight. During the sustained rise
that followed, the three-workday window first exceeded eight on August 19
and the five-workday window on August 20. The daily backlog peaked at
17 on August 21. The rolling rates for missed deadlines also peaked
around that time, at 35.4% on August 20 for the three-workday window
and 31.7% on August 21 for the five-workday window.

The three-workday average fell to eight or below on August 27. The longer
average stayed above eight that day and fell below it on August 28.
[Download all rolling metrics](results/onboarding_rolling_metrics.csv)

## Interpretation and next steps

In this scenario, I would use the three-workday average to prompt an
earlier review and keep the five-workday average for a steadier weekly
view. The daily count still matters. An individual time-sensitive task can
need attention even on a day when both averages stay below eight.

Twenty simulated workdays are enough to demonstrate how the windows react
in this scenario. The results give no estimate of alert accuracy across
actual onboarding cycles. A follow-up would compare several cycles,
review different thresholds with the onboarding team, and track whether
the alerts arrive early enough to act.

## Verification

The input records 168 tasks due, 131 on-time completions, and 34 closures
of older overdue tasks. That leaves three tasks open at the end, which
matches the last row of the CSV. The automated tests cover the starter
pipeline and check the custom pipeline's date order, initial blanks, and
first review date for each window.

## Project links

- [Repository and run instructions](https://github.com/jrwebb7/cintel-04-rolling-monitoring-custom)
- [Analysis API](api.md)
- [Original course template](https://github.com/denisecase/cintel-04-rolling-monitoring)
