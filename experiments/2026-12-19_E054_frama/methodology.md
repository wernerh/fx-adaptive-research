# E054 Methodology (pre-registered 2026-12-19 R856, before any run)

- **Data and range:** Dukascopy EUR/USD 1-minute bid/ask (repo pipeline, stored dataset artifact). **Dev block only**; the script drops
  every bar whose FX trading date is not `dev` **before** any computation. Val and OOS untouched. No new source.
- **Close:** `tsmom.daily_quotes`: bid/ask OPEN of the first bar in [16:00, 16:05) New York per trading date; C(D) = mid. A date is
  valid if this quote exists.
- **High / low:** max mid high and min mid low of the 1-minute bars opening in [16:00 NY previous valid date, 16:00 NY D); mid high =
  (bid high + ask high) / 2, same for low. For the first valid date: all dev bars before 16:00 NY that day.
- **FRAMA:** valid dates only, N = 131 ending at D: older part 65 dates, recent part 66. h1, h2, h = range / number of dates of the older
  part, recent part and full window. Dim = log2((h1 + h2) / h); alpha = exp(-4.6 (Dim - 1)), clipped to [0.01, 1].
  F = F_prev + alpha (C - F_prev), seeded with F = C on the 131st valid date. No fitting.
- **Signal:** s(D) = sign(C(D) - F(D)); exactly 0 -> previous s.
- **Hold:** signed = s(D) x (mid16(D+1) - mid16(D)) in pips, D+1 = next trading date. Never the return ending at D.
- **Test dates:** D >= 2016-01-01. 2015 is warm-up and is not reported as a result.
- **Details fixed now that the backlog draft left open (before any data was seen):** (1) at alpha = 1, F = C exactly, so the previous s is
  kept; the code evaluates sign((1 - alpha)(C - F_prev)), the same quantity without rounding noise; (2) a zero full-window range gives
  Dim = 1; (3) the first-date high/low rule above; (4) exclusion order below (as E050).
- **Exclusions (counted, first failing check in this order):** `no_next`, `missing_now`, `missing_next`, `no_signal`.
- **No look-ahead:** tests in `tests/test_frama.py`: hand-made path; cutting or changing all bars after the 16:00 NY D bar leaves every
  filter value and signal up to D unchanged; daily windows across a US clock change and a missing close; random walk gives no SIGNAL.
- **Pre-registered decision rule (`tsmom.decide_b16`, 1 dev trial):** SIGNAL if mean daily signed return > 1.0 pip AND moving-block
  bootstrap (block 20 dates, 2000 draws, seed 0) 95% CI lower > 0 AND one-sided t-test p < 0.05. WEAK if mean > 0 and (CI lower > 0 or
  p < 0.05). Else NONE. SIGNAL earns B67v (val confirmation); NONE/WEAK close B67v unearned and the family on dev (no other N, W,
  split, bar close, single leg or contrarian sign).
- **Descriptive only (not in rule):** hit rate; long and short dates; flips; by year; mean Dim and alpha; buy-and-hold and E019 on the
  same dates and signal agreement with E019; net per day at bid/ask, SPEC 4, x1.5 and x2 (swap/carry not included).
- **Cost model:** SPEC 4 (bid/ask, slippage 0.1 pip entry, commission 0.1 pip round trip), charged per position run. Descriptive.
- **Command:** `python scripts/run_e054_frama.py | tee backtests/validation_reports/E054_results.txt` (outputs `E054_results.json`,
  `E054_results.txt`, `E054_daily.csv`). Synthetic smoke: `--synthetic` (`E054_synthetic_smoke.json`, random walk, not a result).
