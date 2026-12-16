# Fewer transfers can hide a larger queue

Consider two goals for a city planner. How much work reaches another team? How much unfinished work stays with this team during the day?

New York, Q4 2025, 210 staff and midnight handoffs illustrates the choice. The median roster sends 85,096 requests on to the next team. The full change sends 85,548. Yet the average queue observed before midnight falls from 583.3 to 555.8. The smaller pilot sends 85,083 and averages 572.3 pending. Choose a goal with staff before a trial.

## How to read the table

For each roster the pair is **total transfers / mean pending at non-handoff hour ends**. A four-hour block contributes three observations. A midnight handoff contributes 23 per day, or 2,116 over 92 days. Unfinished work leaves the model at each handoff. Compare rosters within the same row. The observation times differ between policies.

Eight of 24 rows move in opposite directions for transfers and average pending when switching from median to full. These scenarios share inputs. The same request can appear in multiple hourly counts. We cannot infer individual waits, actual service outcomes or the receiving team's workload after transfer.

| Quarter | Staff | Handoff interval | Median | One move at most | Full |
|---|---:|---:|---:|---:|---:|
| New York · 2025 Q4 | 180 | 4 h | 200,140 / 186.5 | 199,873 / 186.3 | 200,143 / 186.1 |
| New York · 2025 Q4 | 180 | 24 h | 186,825 / 1,131.8 | 186,875 / 1,126.8 | 186,997 / 1,124.2 |
| New York · 2025 Q4 | 210 | 4 h | 108,377 / 104.0 | 107,542 / 103.4 | 106,523 / 102.5 |
| New York · 2025 Q4 | 210 | 24 h | 85,096 / 583.3 | 85,083 / 572.3 | 85,548 / 555.8 |
| New York · 2025 Q4 | 240 | 4 h | 53,228 / 53.3 | 52,546 / 52.4 | 51,257 / 50.8 |
| New York · 2025 Q4 | 240 | 24 h | 36,904 / 232.9 | 36,499 / 231.2 | 34,730 / 225.3 |
| New York · 2026 Q3 | 180 | 4 h | 210,741 / 193.5 | 210,479 / 193.3 | 210,389 / 193.8 |
| New York · 2026 Q3 | 180 | 24 h | 201,323 / 1,162.6 | 201,357 / 1,157.3 | 201,404 / 1,153.3 |
| New York · 2026 Q3 | 210 | 4 h | 105,646 / 102.3 | 104,623 / 101.8 | 104,436 / 102.2 |
| New York · 2026 Q3 | 210 | 24 h | 81,202 / 549.2 | 81,082 / 539.7 | 81,068 / 536.1 |
| New York · 2026 Q3 | 240 | 4 h | 42,548 / 45.0 | 42,177 / 44.5 | 42,146 / 44.3 |
| New York · 2026 Q3 | 240 | 24 h | 20,210 / 141.8 | 19,812 / 140.2 | 19,093 / 137.8 |
| Chicago · 2025 Q3 | 50 | 4 h | 331,666 / 299.3 | 331,608 / 299.3 | 331,528 / 299.1 |
| Chicago · 2025 Q3 | 50 | 24 h | 331,513 / 1,579.8 | 331,513 / 1,585.0 | 331,501 / 1,620.4 |
| Chicago · 2025 Q3 | 60 | 4 h | 287,969 / 259.8 | 287,853 / 259.7 | 288,110 / 259.9 |
| Chicago · 2025 Q3 | 60 | 24 h | 287,353 / 1,398.8 | 287,353 / 1,394.5 | 287,341 / 1,424.6 |
| Chicago · 2025 Q3 | 70 | 4 h | 245,926 / 221.9 | 245,657 / 221.7 | 245,462 / 221.5 |
| Chicago · 2025 Q3 | 70 | 24 h | 243,220 / 1,204.4 | 243,220 / 1,193.9 | 243,268 / 1,219.7 |
| New York · 2025 Q3 | 180 | 4 h | 142,915 / 134.6 | 142,639 / 134.5 | 142,436 / 134.6 |
| New York · 2025 Q3 | 180 | 24 h | 128,951 / 821.8 | 128,999 / 816.3 | 128,963 / 809.5 |
| New York · 2025 Q3 | 210 | 4 h | 55,096 / 59.5 | 54,686 / 59.2 | 54,490 / 58.6 |
| New York · 2025 Q3 | 210 | 24 h | 27,899 / 232.6 | 27,762 / 228.3 | 27,320 / 221.7 |
| New York · 2025 Q3 | 240 | 4 h | 21,496 / 22.2 | 20,690 / 21.2 | 19,153 / 19.2 |
| New York · 2025 Q3 | 240 | 24 h | 7,190 / 58.3 | 6,724 / 54.2 | 4,986 / 46.8 |

## Reproduce

Download the repository and extract it. Run `python3 -B pending.py` for raw totals and differences. Run `node verify-pending.mjs` to compare them against the dashboard's roster engine and a separate running-minimum calculation. Use Python 3.9+ and Node 20+. Neither check needs network access.

The same [NYC and Chicago public aggregates](README.md) and six earlier matching weekdays feed each plan. Capacity is fixed at 12 per worker per hour. These are simulations, with no request IDs or observed waiting times. Generated with OpenAI Codex under participant direction.
