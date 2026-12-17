# E053 Methodology (pre-registered 2026-12-17 R811, before any run)

- **Data and range:** Dukascopy EUR/USD 1-minute bid/ask (repo pipeline, cached on the runner), mid derived. **Dev block only**
  (`splits.DEFAULT_PLAN`). The script drops every bar whose FX trading date is not `dev` **before** any computation; val and OOS
  untouched. No external download.
- **Prices:** mid closes as exact integers in 2 x mid x 1e5 units (as E018/E045-E049); all threshold tests are integer arithmetic.
- **State machine (`directional_change.find_trends`, theta = 0.001), from the first dev bar:**
  - uptrend: track the highest close Pmax; downturn confirmed at the first close <= Pmax x (1 - theta);
  - downtrend: track the lowest close Pmin; upturn confirmed at the first close >= Pmin x (1 + theta);
  - before the first confirmation both extremes are tracked, and whichever confirmation comes first sets the direction;
  - weekend and holiday gaps do not reset the state.
- **Overshoot:** PDCC = Pmax x (1 - theta) in the downtrend that follows, Pmin x (1 + theta) in the uptrend;
  OSV = ((close - PDCC) / PDCC) / theta.
- **Signal:** long at the first close in a downtrend with OSV <= -0.31; short at the first close in an uptrend with OSV >= +0.10. The
  confirmation bar counts. At most one signal per trend; a skipped signal is not replaced by a later one. Levels are the medians of the
  paper's seven trained EUR/USD values; nothing is fitted here.
- **Trade (`directional_change.build_dc_trades`):** entry = open of the first bar at or after signal bar + 1 min (<= + 5 min); exit = open of
  the first bar at or after the opposite confirmation bar + 1 min. No stop, target or time limit.
- **Details fixed now, before data:** the exit fill has no delay limit (a late fill is taken, not dropped); exits in the roll window or at
  wide spreads are kept, at the actual bid/ask; an exit and the next entry on the same bar is not an overlap.
- **Skips, counted under the first failing check:** `coverage` (no entry bar within 5 min), `reversed` (opposite confirmation before the
  entry bar), `no_exit` (not closed by the end of dev), `roll` (entry NY time in [16:30, 18:30)), `spread` (entry spread > 2.0 pips),
  `overlap` (entry before the previous trade's exit).
- **Test sample:** trades whose entry NY trading date (17:00 roll) is 2015-08-01..2020-12-31. Earlier trades fall in the paper's own applied
  period: reported separately, not in the decision.
- **Statistic (1 trial):** signed = direction x (mid open exit - mid open entry), pips. `post_jump.evaluate`: mean, median, SD, hit rate,
  one-sided t-test (H1 mean > 0), cluster bootstrap 95% CI of the mean resampling **entry NY trading dates** (2000 draws, seed 0).
- **Decision rule (`directional_change.decide_b66` = E045/E047-E049 thresholds, unchanged from the backlog draft):**
  - < 300 trades -> **NONE**.
  - **SIGNAL** if mean > 1.0 pip AND bootstrap CI lower > 0 AND one-sided t p < 0.05.
  - **WEAK** if mean > 0 and (CI lower > 0 or t p < 0.05), but not SIGNAL.
  - **NONE** otherwise.
- **Reading caution, fixed now:** this exit produces many small wins and few large losses even on a random walk, so the hit rate and the
  median say nothing about an edge; only the mean counts.
- **Descriptive (not trials, do not change the decision):** long and short legs; trades before 2015-08-01; by year; hold-time
  distribution; share of trades spanning a weekend and the mean with and without them; worst trade; drawdown; entry at the confirmation
  bar without the OSV filter; net at bid/ask, SPEC 4, and costs x1.5 and x2. Swap/carry is not included.
- **What follows:** SIGNAL -> B66v val confirmation (own pre-registration, rule unchanged, 1 val trial). Not a LEAD until B66v passes and
  net > 0 at SPEC 4 and costs x1.5 on both blocks. WEAK or NONE -> B66 closed, B66v closed unearned; no re-test with other thresholds,
  OSV levels, exits, one leg or the trend sign.
- **Command (research-batch):** `python scripts/run_e053_dc_overshoot.py | tee backtests/validation_reports/E053_results.txt`
- **Outputs:** `backtests/validation_reports/E053_results.{json,txt}`, `E053_trades.csv` (all dev trades, column `tested`).
- **Tests:** `tests/test_directional_change.py` (14): hand-made path with exact thresholds, confirmation bar as signal bar, agreement with an
  independently written reference, fills and costs, stop-and-reverse, each skip, late exit and weekend flag, no look-ahead (truncation and
  altered future), drawdown, decision rule, no edge on random walks. Synthetic smoke (random walk, not market data): NONE, see
  `backtests/validation_reports/E053_synthetic_smoke.json`.
