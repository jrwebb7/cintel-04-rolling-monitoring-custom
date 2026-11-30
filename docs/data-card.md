# Fellowship onboarding data card

The [fellowship onboarding CSV](https://github.com/jrwebb7/cintel-04-rolling-monitoring-custom/blob/main/data/fellowship_onboarding.csv)
contains 20 simulated workdays from August 3 to 28, 2026. The counts are
fictional and represent one onboarding queue. Each row records the workload
for one Monday-through-Friday workday. The scenario starts with zero
overdue tasks.

| Input column | Meaning |
| --- | --- |
| `workday` | Date of the observation, in ISO format |
| `tasks_due` | Tasks that reached their deadline that workday |
| `tasks_completed_on_time` | Tasks from that day's due group completed by their deadline |
| `overdue_tasks_closed` | Tasks from an earlier due group that were completed that day |

## Derived fields

- **Open tasks** are tasks whose deadlines have passed and that are still
  unfinished at the end of the workday. Subtract completed tasks from
  the day's due count, subtract older overdue closures, and add the
  result to the previous day's open tasks.
- **Missed due-date rate** is the share of the day's due group that missed
  its deadline. A day with zero tasks due has a blank rate.
- **Rolling averages** summarize the current row and the preceding two or
  four workdays. An average is blank until all observations in its window
  are available.
- **Review flags** indicate whether the corresponding rolling average
  of open tasks exceeds eight. A blank average gives a blank flag.

The scenario includes an isolated spike, a sustained increase, and a
recovery period. Its purpose is to compare the timing of rolling signals.

[Read the analysis](index.md)
