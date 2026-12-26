# E055 Methodology (pre-registered 2026-12-26 R942, before any run)

- **Data and range:** Dukascopy EUR/USD 1-minute bid/ask (repo pipeline, stored dataset artifact on the runner), mid derived.
  **Dev block only** (`splits.DEFAULT_PLAN`). The script drops every bar whose FX trading date is not `dev` **before** any
  computation; val and OOS untouched. No external download.
- **H1 bars (`bollinger_squeeze.h1_bars`):** UTC clock hours built from 1-minute mid bars opening in [h, h+1); open = first mid open,
  close = last mid close, high = max mid high, low = min mid low (mid high = (bid_high + ask_high) / 2, likewise low). Hours with
  fewer than 30 one-minute bars are dropped; indicators run over the remaining bars in order.
- **Indicators (`bollinger_squeeze.indicators`, nothing fitted):** BB(20, 2.0) on H1 close, population SD; width W = upper - lower.
  Squeeze at bar i if W(i) <= the 10th percentile (linear interpolation, = numpy default) of W over bars i-119..i (needs 120 widths).
  ATR(14) Wilder: TR(0) = high - low; TR(i) = max(h - l, |h - c(i-1)|, |l - c(i-1)|); first ATR = mean of TR(0..13), then
  ATR(i) = (13 ATR(i-1) + TR(i)) / 14.
- **Signal (`bollinger_squeeze.signals`):** at H1 bar j, if a squeeze occurred at any bar in j-6..j-1 and close(j) > upper(j) -> long;
  close(j) < lower(j) -> short. Uses H1 bars up to j only.
- **Trade (`bollinger_squeeze.build_trades`):** signal stamp = last 1-minute bar of H1 bar j + 1 min; entry = mid open of the first
  1-minute bar at or after the stamp (<= + 5 min). Stop = entry mid -/+ 2 x ATR(14)(j); target = entry mid +/- 3 x stop distance.
  Exit at the stop or target level when a 1-minute mid low/high crosses it; stop first if both in one minute. Else time exit at the
  mid open of the first 1-minute bar of the 48th valid H1 bar after the H1 bar holding the entry. A position still open at the
  last dev bar is closed at that bar's mid close and counted (`end`).
- **Details fixed now, before data:** (1) the entry minute's own high/low count for the stop/target scan (they occur after its open);
  (2) a stop gapped through fills at that minute's mid open; a target fills at its level, never better (SPEC 4: no positive
  slippage); (3) the time exit counts valid H1 bars (>= 30 minutes), so it spans weekends; (4) one position at a time: a signal whose
  stamp is before the open position's exit is skipped (`overlap`); a signal at the exit minute is allowed; (5) exits in the roll
  window or at wide spreads are kept.
- **Skips, counted under the first failing check:** `overlap`, `coverage` (no entry bar within 5 min), `roll` (entry NY time in
  [16:30, 18:30)), `spread` (entry spread > 2.0 pips).
- **Test sample:** trades whose entry NY trading date (17:00 roll) is 2015-02-01..2020-12-31 (January 2015 is indicator warm-up);
  earlier trades are reported separately, not in the decision.
- **Statistic (1 trial):** signed = direction x (exit mid - entry mid), pips. `post_jump.evaluate`: mean, median, SD, hit rate,
  one-sided t-test (H1 mean > 0), cluster bootstrap 95% CI of the mean resampling **entry NY trading dates** (2000 draws, seed 0).
- **Decision rule (`bollinger_squeeze.decide_b68` = E045/E047-E049/E053 thresholds, unchanged from the backlog draft):**
  - < 300 trades -> **NONE**.
  - **SIGNAL** if mean > 1.0 pip AND bootstrap CI lower > 0 AND one-sided t p < 0.05.
  - **WEAK** if mean > 0 and (CI lower > 0 or p < 0.05).
  - else **NONE**. A SIGNAL earns B68v (val confirmation, its own experiment). NONE or WEAK closes the family on dev: no re-test with
    other band, percentile, window, stop, target, time exit or the fade sign.
- **Descriptive only (not in the rule, must not pick a variant):** long and short legs; exits by stop / target / time / end; by year;
  hit rate and gross profit factor; hold and ATR quantiles; costs: net bid/ask (half entry spread + half exit-minute spread), SPEC 4
  (+0.1 pip entry slippage, +0.1 pip on stop exits, 0.1 pip commission), costs x1.5 and x2; the same trade rules on all band breaks
  without the squeeze gate.
- **Tests (tests/test_bollinger_squeeze.py):** H1 bar construction and 30-minute floor; BB width / percentile / squeeze and Wilder
  ATR on hand-made series; truncating bars after j leaves signal(j) unchanged; trade exits on hand-made paths (stop first, stop gap,
  target at level, short mirror, 48-bar time exit, end close); overlap / roll / spread / coverage skips; decision rule; no SIGNAL on
  a random walk. Synthetic smoke: `python scripts/run_e055_bollinger_squeeze.py --synthetic` -> NONE (12 trades, random walk).
- **Command:** `python scripts/run_e055_bollinger_squeeze.py | tee backtests/validation_reports/E055_results.txt`
