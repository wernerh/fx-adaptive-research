# E053 Results

**Run:** GitHub Actions run 50150494725, 2026-12-17 (outputs commit 2f58da6; code commit a4415e4). Block: **dev only** (2,240,215 EUR/USD
bars, 2015-01-01 22:00 UTC -> 2020-12-31 21:59 UTC; tested entries 2015-08-01..2020-12-31). Val and OOS untouched. Data: stored E001 dataset
artifact, verified against the recorded quality report in the same run. Run 50139002963 failed before E053 ran and produced no result.
**Raw outputs:** `backtests/validation_reports/E053_results.json`, `backtests/validation_reports/E053_results.txt`,
`backtests/validation_reports/E053_trades.csv`. All figures below are copied from those files.

## Counts (all dev)
Trends 25,140; with a signal 21,316 (6,393 at the confirmation bar); trades 20,559, of which **16,594 tested** and 3,965 before 2015-08-01.
Skipped: coverage 4, reversed 0, no_exit 1, roll 712, spread 40, overlap 0.

## B66 (1 trial; entry-NY-trading-date cluster bootstrap, 2000 draws, seed 0)
| n | dates | mean pips | median | SD | hit | t | t p (one-sided, rounded by script) | 95% CI | decision |
|---|---|---|---|---|---|---|---|---|---|
| 16594 | 1408 | 0.605 | 4.75 | 13.973 | 0.6474 | 5.578 | 0.0 | (0.404, 0.797) | **WEAK** |

## Cost check (descriptive; swap/carry not included)
| | mean pips per trade |
|---|---|
| mid | 0.605 |
| bid/ask | 0.293 |
| SPEC 4 | 0.093 |
| costs x1.5 | **-0.163** |
| costs x2 | -0.419 |

SPEC 4 total +1541.8 pips against a maximum drawdown of 1324.5 pips. Median entry and exit spread 0.3 pips.

## Descriptive (not tested)
- Long leg n 7560, +0.628, CI (0.311, 0.912); short leg n 9034, +0.586, CI (0.275, 0.867).
- Before 2015-08-01 (the paper's applied period): n 3965, +0.583, CI (0.131, 1.01); SPEC 4 net +0.072, x1.5 -0.183.
- Entry at the confirmation bar without the OSV filter: n 19636, +0.58, CI (0.384, 0.761); SPEC 4 net +0.069, x1.5 -0.186.
- By year mean (n): 2015 +0.742 (2025); 2016 +0.575 (3800); 2017 +0.701 (2712); 2018 +0.315 (2944); 2019 +1.177 (1557); 2020 +0.477 (3556).
- Weekend-spanning trades: share 0.0114, n 190, -3.303, CI (-6.331, -0.459); all others n 16404, +0.65, CI (0.445, 0.845).
- Hold: median 47 min, mean 127.9, q95 377.3, max 4509. Worst trade -193.35 pips, best +68.35. Gross mid drawdown 757.9 pips.
