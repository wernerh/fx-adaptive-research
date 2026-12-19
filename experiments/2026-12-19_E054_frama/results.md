# E054 Results

**Run:** GitHub Actions run 50511687954, 2026-12-19 (outputs commit b1cdc1b; code commit 999ffef). Block: **dev only** (2,240,215 EUR/USD
bars, 2015-01-01 22:00 UTC -> 2020-12-31 21:59 UTC; test dates 2016-01-04..2020-12-30). Val and OOS untouched.
**Raw outputs:** `backtests/validation_reports/E054_results.json`, `backtests/validation_reports/E054_results.txt`,
`backtests/validation_reports/E054_daily.csv`. All figures below are copied from those files. n, mean, median, SD, hit rate and t were
recomputed from `E054_daily.csv` when recording and match.

## Counts (all dev)
Trading dates 1562; valid dates 1555; **test days 1290**. Excluded: no_next 1, missing_now 5, missing_next 5, no_signal 0.

## B67 (1 trial; moving-block bootstrap, block 20 dates, 2000 draws, seed 0)
| n | mean pips/day | median | SD | hit | t | t p (one-sided) | 95% CI | decision |
|---|---|---|---|---|---|---|---|---|
| 1290 | -0.568 | -2.325 | 50.248 | 0.486 | -0.406 | 0.6577 | (-3.235, 2.191) | **NONE** |

## Cost check (descriptive; swap/carry not included)
| | mean pips per day |
|---|---|
| mid | -0.568 |
| bid/ask | -0.613 |
| SPEC 4 | -0.644 |
| costs x1.5 | -0.683 |
| costs x2 | -0.721 |

203 round trips, 6.35 days each on average; SPEC 4 net -4.096 pips per round trip. Median entry spread 0.2 pips.

## Descriptive (not tested)
- Long days n 646, +0.536; short days n 644, -1.676. Buy-and-hold on the test dates +1.105 pips/day.
- By year mean (n, flips): 2016 -4.078 (260, 35); 2017 +2.886 (258, 50); 2018 -2.850 (258, 48); 2019 -0.412 (258, 32); 2020 +1.657 (256, 32).
- Filter: mean Dim 1.533; mean alpha 0.1425, median 0.0762; median |close - FRAMA| 59.77 pips.
- E019 (12-month momentum) on the 1285 shared dates -0.726, E054 on the same dates -0.819; signal agreement 0.5899.
