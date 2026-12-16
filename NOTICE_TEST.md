# How early must shifts be fixed?

Can a planner still use the proposal if rosters must be final four weeks before each workday? Each row simulates the same final 64 dates of one quarter. Earlier dates supply history. Do not compare these totals directly with the full 92-day dashboard.

Read each triplet as **median transfers / pilot savings / full savings**. Positive savings mean fewer transfers than the median roster with the same notice. Negative means more. The pilot moves at most one person a day. Both alternatives optimize hourly coverage, even when transfers happen less often.

The roster is fixed at the start of the cutoff date. Only completed matching weekdays are available. For a Friday with seven days of notice, the previous Friday is still starting at cutoff, so the newest usable Friday is two weeks back. At 0, 7, 14 and 28 days of notice the most recent input is 7, 14, 21 and 35 days old. Each plan uses six matching days. This assumes immediate data availability after midnight and daily planning, without holidays, individual work rules or late corrections.

| City and quarter | Staff | Notice in days | Hourly | Every 4 hours | Midnight |
|---|---:|---:|---:|---:|---:|
| New York · 2025 Q4 | 180 | 0 | 141,767 / +355 / +111 | 138,377 / +271 / +154 | 127,499 / -50 / -172 |
| New York · 2025 Q4 | 180 | 7 | 141,860 / +292 / +202 | 138,397 / +280 / +117 | 127,371 / +39 / -86 |
| New York · 2025 Q4 | 180 | 14 | 142,688 / +426 / +708 | 139,334 / +426 / +621 | 127,277 / -36 / -123 |
| New York · 2025 Q4 | 180 | 28 | 144,015 / +391 / +890 | 140,327 / +313 / +428 | 127,399 / -72 / -270 |
| New York · 2025 Q4 | 210 | 0 | 84,865 / +674 / +1,457 | 78,344 / +667 / +1,779 | 61,308 / +54 / -338 |
| New York · 2025 Q4 | 210 | 7 | 84,775 / +356 / +956 | 78,291 / +386 / +1,196 | 61,529 / -7 / +59 |
| New York · 2025 Q4 | 210 | 14 | 85,877 / +572 / +1,578 | 79,481 / +637 / +1,748 | 61,698 / +14 / +196 |
| New York · 2025 Q4 | 210 | 28 | 86,892 / +615 / +1,354 | 80,559 / +815 / +1,716 | 61,058 / +35 / +2 |
| New York · 2025 Q4 | 240 | 0 | 46,032 / +281 / +356 | 39,516 / +296 / +514 | 28,846 / +150 / +407 |
| New York · 2025 Q4 | 240 | 7 | 46,798 / +394 / +697 | 40,067 / +254 / +665 | 29,418 / +355 / +918 |
| New York · 2025 Q4 | 240 | 14 | 47,374 / +427 / +910 | 41,186 / +452 / +1,338 | 29,857 / +326 / +1,505 |
| New York · 2025 Q4 | 240 | 28 | 48,719 / +516 / +1,428 | 42,567 / +572 / +1,700 | 31,543 / +561 / +2,522 |
| New York · 2026 Q3 | 180 | 0 | 141,030 / +247 / +103 | 137,722 / +27 / -152 | 130,990 / +0 / -47 |
| New York · 2026 Q3 | 180 | 7 | 141,048 / +222 / +168 | 137,623 / +78 / -7 | 130,990 / +0 / +73 |
| New York · 2026 Q3 | 180 | 14 | 141,400 / +341 / +372 | 137,644 / +114 / -48 | 130,942 / +0 / +145 |
| New York · 2026 Q3 | 180 | 28 | 142,024 / +405 / +1,068 | 138,246 / +205 / +399 | 130,646 / +0 / +44 |
| New York · 2026 Q3 | 210 | 0 | 75,219 / +216 / +101 | 65,274 / +795 / +1,032 | 48,371 / +31 / +21 |
| New York · 2026 Q3 | 210 | 7 | 75,250 / +130 / +243 | 65,354 / +653 / +1,203 | 48,149 / +188 / +166 |
| New York · 2026 Q3 | 210 | 14 | 75,709 / +168 / +399 | 66,028 / +724 / +1,213 | 48,135 / +256 / +405 |
| New York · 2026 Q3 | 210 | 28 | 75,969 / +59 / +37 | 66,566 / +543 / +322 | 47,962 / +101 / +381 |
| New York · 2026 Q3 | 240 | 0 | 33,681 / +383 / +606 | 23,793 / +359 / +656 | 9,463 / +342 / +864 |
| New York · 2026 Q3 | 240 | 7 | 33,713 / +256 / +404 | 24,019 / +254 / +641 | 9,147 / +278 / +1,183 |
| New York · 2026 Q3 | 240 | 14 | 34,421 / +282 / +946 | 24,940 / +174 / +828 | 9,176 / +198 / +1,151 |
| New York · 2026 Q3 | 240 | 28 | 34,773 / +213 / +533 | 25,462 / +308 / +687 | 8,691 / +200 / +1,098 |
| Chicago · 2025 Q3 | 50 | 0 | 230,413 / +199 / +307 | 230,091 / +55 / +114 | 229,976 / +0 / +12 |
| Chicago · 2025 Q3 | 50 | 7 | 230,492 / +241 / +381 | 230,135 / +88 / +150 | 230,003 / +27 / +39 |
| Chicago · 2025 Q3 | 50 | 14 | 230,468 / +211 / +342 | 230,100 / +43 / +124 | 230,003 / +27 / +39 |
| Chicago · 2025 Q3 | 50 | 28 | 230,433 / +206 / +332 | 230,100 / +71 / +124 | 230,003 / +27 / +39 |
| Chicago · 2025 Q3 | 60 | 0 | 200,211 / +229 / +382 | 199,586 / +122 / +136 | 199,256 / +0 / +12 |
| Chicago · 2025 Q3 | 60 | 7 | 200,261 / +256 / +380 | 199,573 / +121 / +158 | 199,283 / +27 / +27 |
| Chicago · 2025 Q3 | 60 | 14 | 200,271 / +206 / +405 | 199,560 / +84 / +160 | 199,283 / +27 / +27 |
| Chicago · 2025 Q3 | 60 | 28 | 200,409 / +229 / +440 | 199,640 / +71 / +101 | 199,283 / +0 / +39 |
| Chicago · 2025 Q3 | 70 | 0 | 170,816 / +332 / +445 | 169,795 / +241 / +376 | 168,543 / +0 / +0 |
| Chicago · 2025 Q3 | 70 | 7 | 171,050 / +406 / +503 | 170,045 / +280 / +535 | 168,570 / +27 / +27 |
| Chicago · 2025 Q3 | 70 | 14 | 171,023 / +335 / +463 | 169,981 / +248 / +433 | 168,563 / +27 / +20 |
| Chicago · 2025 Q3 | 70 | 28 | 171,252 / +238 / +385 | 170,376 / +143 / +560 | 168,563 / +0 / -7 |
| New York · 2025 Q3 | 180 | 0 | 100,782 / +387 / +217 | 95,436 / +310 / +395 | 85,455 / +0 / +36 |
| New York · 2025 Q3 | 180 | 7 | 100,943 / +383 / +158 | 95,787 / +528 / +443 | 85,359 / -12 / -12 |
| New York · 2025 Q3 | 180 | 14 | 101,442 / +643 / +813 | 96,280 / +845 / +1,199 | 85,406 / +35 / +32 |
| New York · 2025 Q3 | 180 | 28 | 101,883 / +332 / +602 | 96,288 / +478 / +900 | 85,347 / +24 / -25 |
| New York · 2025 Q3 | 210 | 0 | 47,263 / +170 / +340 | 35,162 / +141 / +183 | 17,063 / +49 / +55 |
| New York · 2025 Q3 | 210 | 7 | 47,080 / +5 / +23 | 35,036 / +16 / -189 | 16,437 / -90 / -168 |
| New York · 2025 Q3 | 210 | 14 | 47,524 / +178 / +384 | 35,467 / +240 / +296 | 16,322 / +74 / +333 |
| New York · 2025 Q3 | 210 | 28 | 48,338 / +318 / +264 | 36,564 / +529 / +434 | 16,782 / +196 / +315 |
| New York · 2025 Q3 | 240 | 0 | 18,026 / +410 / +1,100 | 11,899 / +374 / +1,430 | 3,648 / +269 / +1,480 |
| New York · 2025 Q3 | 240 | 7 | 18,149 / +382 / +865 | 11,952 / +346 / +987 | 3,283 / +334 / +1,016 |
| New York · 2025 Q3 | 240 | 14 | 18,457 / +487 / +859 | 12,588 / +548 / +930 | 3,191 / +216 / +959 |
| New York · 2025 Q3 | 240 | 28 | 19,325 / +627 / +1,398 | 14,027 / +895 / +2,045 | 3,232 / +234 / +931 |

Run `python3 -B notice.py` from the extracted folder. The model reuses the frozen [NYC](https://data.cityofnewyork.us/d/erm2-nwe9) and [Chicago](https://data.cityofchicago.org/d/v6vf-nfxy) counts in index.html. These are retrospective simulations under a fixed 12 requests per staff-hour. They do not measure actual transfers, waiting times or savings. The same dates appear in multiple scenarios. Generated with OpenAI Codex.
