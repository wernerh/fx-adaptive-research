# E055 Results

**Run:** GitHub Actions run 51903571367, 2026-12-26 (outputs commit ee431e3; code commit aa05cdf). Block: **dev only** (2,240,215 EUR/USD
bars, 2015-01-01 22:00 UTC -> 2020-12-31 21:59 UTC; test entries 2015-02-02..2020-12-31). Val and OOS untouched.
**Raw outputs:** `backtests/validation_reports/E055_results.json`, `backtests/validation_reports/E055_results.txt`,
`backtests/validation_reports/E055_trades.csv`. All figures below are copied from those files. n, dates, mean, median, SD, hit rate, t, p and
SPEC 4 net were recomputed from `E055_trades.csv` (rows with `tested` = True) when recording and match.

## Counts (all dev)
H1 bars 37388; squeeze bars 4611; signals 2272 (long 1087, short 1185); trades 666, of which 656 tested and 10 before the test start.
Skipped: overlap 1596, coverage 2, roll 7, spread 1.

## B68 (1 trial; entry-NY-trading-date cluster bootstrap, 2000 draws, seed 0)
| n | dates | mean pips/trade | median | SD | hit | t | t p (one-sided) | 95% CI | decision |
|---|---|---|---|---|---|---|---|---|---|
| 656 | 542 | +2.112 | -21.452 | 50.925 | 0.3293 | 1.062 | 0.1442 | (-1.752, 6.029) | **NONE** |

## Cost check (descriptive; swap/carry not included)
| | mean pips per trade |
|---|---|
| mid | +2.112 |
| bid/ask | +1.766 |
| SPEC 4 | +1.503 |
| costs x1.5 | +1.198 |
| costs x2 | +0.893 |

SPEC 4 net hit rate 0.3293, profit factor 1.076. Median entry spread 0.3 pips.

## Descriptive (not tested, must not pick a variant)
- Long leg n 319, +3.766 (CI (-2.222, 9.765)); short leg n 337, +0.547 (CI (-4.601, 6.096)).
- Exits: stop 418 (mean -29.457), target 113 (+88.870), time 124 (+29.302), end 1. Gross mid profit factor 1.11; total +1385.6 pips.
- Hold minutes median 1179 (5% 69, 95% 5760). ATR(14) pips median 14.2 (5% 7.85, 95% 25.24).
- By year mean (n): 2015 +8.332 (104); 2016 -1.109 (101); 2017 -0.486 (109); 2018 +1.911 (113); 2019 -3.374 (128); 2020 +8.910 (101).
- Same trade rules without the squeeze gate: n 1213, +2.210, CI (-0.736, 5.455), t p 0.0761; SPEC 4 net +1.618, x1.5 +1.322.
