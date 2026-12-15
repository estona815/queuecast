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

## Data provenance

[New York City 311 Service Requests](https://data.cityofnewyork.us/d/erm2-nwe9) and [City of Chicago 311 Service Requests](https://data.cityofchicago.org/d/v6vf-nfxy). Each sample includes 42 days of history before the quarter. Requests are grouped by creation date and hour in local wall time. Repeated hours are combined. Evaluation excludes the initial history. Historical portal corrections can change totals. This is an independent educational simulation with no affiliation with either city.
