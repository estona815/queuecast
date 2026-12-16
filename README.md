# QueueCast · 311 capacity lab

**Download the [ZIP](https://github.com/estona815/queuecast/archive/refs/heads/main.zip), extract it and open index.html.** Everything runs offline. No signup, API key or package installation is needed.

![New York 311 shift replay with the largest daily increase selected](preview.png)

## Why the worst day is on the first screen

A city can improve its quarterly staffing score while leaving more requests uncovered on a particular day. In the default New York replay, the scenario plan cuts modeled excess by 1,644 requests over the quarter. On December 19 it increases excess from 754 to 838. QueueCast opens on that day so a planner can see exactly which shifts lost coverage.

### Check the math

At 210 staff, select New York Q4 and **Largest increase**. On December 19, the midnight and 04:00 shifts have 24 and 72 fewer requests above capacity. The other shifts have 108, 36, 24 and 12 more. The net is 180 − 96 = 84 more. Open **Check the math** to trace each hour against both capacities. Each hour starts fresh. These are modeled differences, not observed staffing outcomes. The preview image predates the hourly table.

## A fair comparison

QueueCast is an offline capacity simulator for municipal 311 intake. Both plans use the same headcount and the six most recent matching weekdays. One plan estimates typical demand using the median for each hour. The other tests each additional staff assignment against all six historical days, choosing the shift where it covers the most additional requests. Neither plan sees the day being evaluated.

There are six four-hour shifts. Each person works one shift and can handle an assumed 12 requests an hour. At least one person stays on each shift. Because the marginal benefit of an extra person can only fall within a shift, choosing the largest remaining benefit is exact for this objective. A separate dynamic program checked all 1,104 scenario allocations.

## Try to break it

Open index.html locally and click Try a counterexample. At 180 staff in New York in Q3 2025 the scenario plan leaves 66 more requests above capacity. Switch to 240 staff and it leaves 1,841 fewer. Across four 92-day samples and three headcounts per sample, it reduced modeled excess in 11 of 12 comparisons. Those comparisons share observations.

The 3,444,732 service requests come from NYC Open Data and the Chicago Data Portal. Only hourly counts are included. A city could test proposed rosters before changing shifts. The model omits carryover, service complexity, breaks and travel. It cannot establish savings or waiting-time improvements. The next test would compare shadow schedules with local handling times and actual staffing constraints.

## Build and disclosure

This entry packages the QueueCast engine developed during the event with an English interface, a replay dataset and a verification script. OpenAI Codex generated the code, tests, analysis and submission materials under participant direction. Python prepared the aggregate data. The browser runs plain JavaScript, HTML and CSS without model calls. Node.js runs the independent algorithm check. Data links, assumptions and exact reproduction instructions are in the repository.

## Reproduce the comparisons

Run `node verify.mjs` with Node.js 24 from the extracted directory. It reads the engine and aggregate counts from index.html. It checks the twelve quarterly totals and compares the six-shift greedy allocation with a dynamic program over all feasible staffing budgets. Optimality concerns six prior weekday observations, not future demand.

| Dataset | Evaluation records | Staff scenarios |
| --- | ---: | --- |
| New York Q4 2025 | 973,803 | 180, 210, 240 |
| New York Q3 2026 | 995,815 | 180, 210, 240 |
| Chicago Q3 2025 | 552,301 | 50, 60, 70 |
| New York Q3 2025 | 922,813 | 180, 210, 240 |

## When the ranking reverses

[Replay a queue](https://estona815.github.io/queuecast/handoff.html) or open handoff.html offline. Run `node matrix.mjs` to reproduce this table or add `--json` for both raw counts. We freeze each roster and transfer unfinished work to another team at the indicated intervals, starting at midnight. Positive numbers mean the scenario roster hands off fewer requests. Negative numbers favour the median roster.

The scenario roster has fewer handoffs in 11 of 12 hourly comparisons, 10 at four hours and 7 at midnight. Several rows use the same arrivals. These counts describe the sample and cannot predict the chance of success.

| Sample | Staff | Hourly | 4 hours | Midnight | Quarter end | Median risk | Scenario risk |
|---|---:|---:|---:|---:|---:|---:|---:|
| New York · 2025 Q4 | 180 | +55 | -3 | -172 | 0 | 55 | 172 |
| New York · 2025 Q4 | 210 | +1,644 | +1,854 | -452 | +96 | 1854 | 452 |
| New York · 2025 Q4 | 240 | +1,287 | +1,971 | +2,174 | 0 | 2174 | 0 |
| New York · 2026 Q3 | 180 | +668 | +352 | -81 | 0 | 668 | 81 |
| New York · 2026 Q3 | 210 | +388 | +1,210 | +134 | 0 | 1210 | 0 |
| New York · 2026 Q3 | 240 | +426 | +402 | +1,117 | -72 | 1117 | 0 |
| Chicago · 2025 Q3 | 50 | +379 | +138 | +12 | 0 | 379 | 0 |
| Chicago · 2025 Q3 | 60 | +289 | -141 | +12 | 0 | 289 | 141 |
| Chicago · 2025 Q3 | 70 | +504 | +464 | -48 | 0 | 504 | 48 |
| New York · 2025 Q3 | 180 | -66 | +479 | -12 | 0 | 479 | 66 |
| New York · 2025 Q3 | 210 | +458 | +606 | +579 | -48 | 606 | 0 |
| New York · 2025 Q3 | 240 | +1,841 | +2,343 | +2,204 | +300 | 2343 | 0 |

**Reading the risk columns.** For each of the first three policies, subtract the lower handoff total from each roster's total. The largest gap for each roster is its worst regret in requests. Quarter-end is shown separately as a stress test because it permits work to accumulate for 92 days. The columns measure neither delay nor a probability.

For New York Q4 2025 at 180 staff, the scenario plan wins by 55 hourly but loses by 3 at shift change and by 172 at midnight. If minimising the largest gap across these three policies matters most, the median plan has the smaller gap (55 vs 172). At 210 staff that choice reverses (1,854 vs 452). When the actual handoff policy is known, read its own column instead.

The check uses the lab's roster engine. It independently computes backlog at each boundary by scanning the window backward for the largest cumulative excess of arrivals over capacity, allowing zero. Spare capacity before a surge cannot serve future arrivals. Both service capacity and handoffs are simulated.

## Data provenance

[New York City 311 Service Requests](https://data.cityofnewyork.us/d/erm2-nwe9) and [City of Chicago 311 Service Requests](https://data.cityofchicago.org/d/v6vf-nfxy). Each sample includes 42 days of history before the quarter. Requests are grouped by creation date and hour in local wall time. Repeated hours are combined. Evaluation excludes the initial history. Historical portal corrections can change totals. This is an independent educational simulation with no affiliation with either city.

## Does a later data release change the result?

The demo retains its original counts. On December 15, 2026 UTC, seven of 11,856 unique city-hours differed by one request each from the portal aggregates. All seven were in New York. The four evaluation quarters contained 3,444,735 requests on recheck, up three. The comparison includes 42 days of history per quarter. The overlapping 42 days in the two New York 2025 samples are checked once against the portal.

**One request can move an entire shift assignment.** In the 240-person New York Q3 2026 simulation, the July 15 noon count changed from 650 to 649. On August 19 the rounded noon forecast dropped from 658 to 657. The median allocation moved one person from the noon shift to the 16:00 shift. Its modeled excess fell from 427 to 397 that day. The scenario plan's advantage for the quarter fell from 426 to 396. Both snapshots favor that plan in 11 of 12 comparisons. These are modeled differences under fixed assumptions. Neither city's actual staffing or wait times were measured.

From the extracted folder, run the following checks. The app needs no network connection.

- `node revisions.mjs` replays all twelve comparisons offline with the seven differences applied to a copy. The last lines show the affected day, shift allocations from midnight and 24 hourly forecasts.
- `python3 -B audit.py` checks the overlapping periods and computes the December 19 example from frozen counts and the two fixed 210-person rosters. The 10,173 requests are recorded counts. The 754 and 838 above capacity are simulated.
- `python3 -B audit.py --spot` checks those 24 hours against NYC Open Data. `--live` compares the complete history and evaluation data with both portals. These optional checks use curl, request only hourly aggregates and can take several minutes. A difference returns a nonzero exit code and prints sample discrepancies. Missing groups stop the comparison. Portal values can change again.

OpenAI Codex prepared this supplementary data check and replay.

## What if teams hand off four hours apart but start at different times?

Open [the clock comparison](clock.html). The original four-hour scores use cuts at 00, 04, 08, 12, 16 and 20. Changing just the handoff clock allows unfinished work to cross shifts and midnight. The simulation starts empty, uses the same frozen local-hour bins and charges all work still queued at the quarter boundary. The option to omit incomplete windows changes the observation period. It is a sensitivity check only. The New York fall clock change remains one merged hour in this dataset.

Run `node verify-clock.mjs` with Python 3 installed. The JS replay feeds arrivals through a queue. Python independently calculates the maximum suffix sum in each window. Both use the project's frozen inputs. The 12 scenarios reuse four historical series. Simulated transfers are not measured waiting times.
