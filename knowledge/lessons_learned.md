# Lessons learned

Process and methodology lessons. Use templates/lessons_learned_template.md for each entry.

### 2026-11-07: design lessons carried in from the planning stage
- **[ASSUMPTION]** Retail round-trip costs on EUR/USD (~0.2 to 1.0 pip with spread and slippage) can wipe out the expectancy of very short holds. Holding time must be tested against costs, not chosen up front.
- **[ASSUMPTION]** Test for a cost-free directional signal (E001) before backtesting strategies. If there is no conditional signal, strategy tuning only fits noise.
- Agents interpret; code computes. Every number must trace to a script output.

### 2026-11-07: literature changes the first experiment
- **Context:** R000 literature review
- **Observation:** published time-of-day and fixing effects mean a session predictor can look good just by picking up a scheduled drift.
- **Evidence label:** [PUB]
- **Lesson:** always compare against an unconditional same-window benchmark, and split windows around known fixes and releases.
- **Action:** added the `unconditional_long` predictor and a pre/post-fix breakdown to E001.

### 2026-11-07: E001 came back NONE; the cheap test did its job
- **Context:** E001
- **Observation:** a cost-free signal test across 2,193 days found nothing. Backtesting S002/S003 first would have meant tuning stops and targets on noise.
- **Evidence label:** [EXP]
- **Lesson:** keep running the cheapest falsification test before building strategies.
- **Action:** S002/S003 deprioritised. Next tests target a different hypothesis (S001, within London) or a different outcome window (E006), each counted as a new trial.

### 2026-11-07: break coverage
- **Observation:** London breaks the Asian range on about 97% of days, so "breakout" without a filter is not a selective event.
- **Action:** S001 relies on its Asian-range/ATR filter; test whether that filter matters (E004 vs an unfiltered variant).

### 2026-11-07: the core hypothesis failed three independent ways
- **Context:** E001, E004, E006
- **Observation:** no cross-session directional information for the 4-hour or 1-hour US windows, and the most popular London setup loses even before slippage.
- **Evidence label:** [EXP] [BT]
- **Lesson:** simple price-structure features from earlier sessions carry no usable directional information for EUR/USD in 2015-2023. Further tuning of these features on dev is likely to find only noise (22 trials used so far).
- **Action:** pivot the next research to a different information source (scheduled events / volatility timing) rather than more session-price variants. See agent_decision_log R002.

### 2026-11-07: metric definition
- **Observation:** `costs_share_of_gross` excludes the spread, because gross P&L is measured bid/ask. E004 showed 0.98% while total costs were clearly larger.
- **Action:** add a mid-price gross metric so the full cost share is visible (pipeline backlog).

### 2026-11-07: published fix-reversal effect not usable in EUR/USD dev (E007)
- **Context:** E007
- **Observation:** pre/post-fix returns had the published sign but only ~0.5-0.6 pips with CIs spanning 0; month-end subsets went the other way (post-fix ME -4.5 pips, n=72, driven by few large moves).
- **Evidence label:** [EXP]
- **Lesson:** a published effect (largely USD-index/earlier samples) can shrink below cost in one pair and 2015-2020. Small month-end subsets produce wide, unstable means; treat mean-only CI exclusions with n<100 as hypothesis-generating at most.
- **Action:** B1 closed (NONE). Month-end continuation logged as exploratory backlog item B8 (val only, pre-registered).

### 2026-11-07: session ranges add ~nothing to volatility forecasts beyond prior ATR (E008)
- **Context:** E008
- **Observation:** raw-pips correlation of Asia/London range with |US move| was 0.14-0.21, but the partial IC given prior 14-day ATR was 0.06/0.05 (Asia, CI just above 0) and ~0 (London).
- **Evidence label:** [EXP]
- **Lesson:** most of the apparent "busy session -> busy US session" link is the volatility regime. Always control for prior ATR (and avoid shared-denominator ratios) before calling a magnitude predictor useful.
- **Action:** B2 closed (NOT_USEFUL); prior ATR alone is the default volatility filter for later strategy tests.

### 2026-11-07: a 192-cell scan finds one strong hour, and it is the thinnest one (E009)
- **Context:** E009
- **Observation:** the only cells clearing a Bonferroni bar sit in the NY 18:00 hour, right after the 17:00 roll, where spreads are widest and quotes least representative.
- **Evidence label:** [EXP]
- **Lesson:** in thin, post-roll hours, mid-quote drift can come from quote/spread dynamics on one venue. Any hour-of-day effect must be checked at actual bid/ask before it counts, and weekday splits of a pooled effect are mostly noise.
- **Action:** B9/B10 (val only, 1 trial each) report spread and net bid/ask results alongside the pre-registered rule.

### 2026-11-08: fix-reversal effects in EUR/USD are sub-pip at both London and ECB fixes (E007, E010)
- **Context:** E010
- **Observation:** ECB pre-fix hour shows a USD-up mean of +0.76 pips with a bootstrap CI above 0, yet the hit rate is 0.508; the post-fix hour shows nothing. Same pattern as E007 for London.
- **Evidence label:** [EXP]
- **Lesson:** the published USD-into-fix effect, if present in EUR/USD mid quotes, is a tail-driven fraction of a pip per hour, far below round-trip cost. A CI that excludes 0 with a coin-flip hit rate means a few large days, not a tradable drift.
- **Action:** B4 closed (WEAK, not sent to val). Expect B5 (Tokyo fix) to be weaker still after Asian-hours spreads; run it as pre-registered but with a low prior.

### 2026-11-08: Tokyo fix differs from London/ECB: small but consistent (E011)
- **Context:** E011
- **Observation:** both Tokyo windows move in the predicted direction with hit rates 0.53-0.54 (London/ECB were ~0.51 with tail-driven means). Post-fix hour +0.79 pips mid; descriptive net at bid/ask +0.48 pips. Still below the pre-registered 1-pip bar.
- **Evidence label:** [EXP]
- **Lesson:** a "fails only the size bar" WEAK is still WEAK. The 1-pip bar was set before data; a descriptive cost check that looks positive is not a reason to send it to val. Across 3 fix tests (6 trials, plus 220 others on dev) one sub-pip consistent result is within what multiple testing produces.
- **Action:** B5 closed, B5v not queued. Fix-reversal line (B1, B4, B5) exhausted on dev. Any Tokyo-post re-test needs fresh data and a human decision, like B7.

### 2026-11-08: Hourly-scan candidates shrink on val and rollover hours cost too much (E012)
- **Context:** E012 (val confirmation of E009 cells Wed/Thu NY 18:00)
- **Observation:** dev means +1.33/+1.24 pips fell to +0.65/+0.94 on val with CIs including 0. Median entry spread at 18:00 NY was 1.5-1.7 pips, so net results were negative at every cost level.
- **Evidence label:** [EXP]
- **Lesson:** picking 2 of 192 cells gives roughly 50% shrinkage on fresh data, as expected from selection. Hours next to the 17:00 NY roll have the widest spreads of the day; any drift there must clear ~2 pips round trip before it matters. Screen hourly-scan candidates against the cost at that hour before spending val trials.
- **Action:** B9/B10 closed. No ready backlog items left; next run does a refill pass. New items should target liquid hours (spread < 0.5 pip) or event-driven mechanisms.

### 2026-11-08: Event-driven, literature-backed test gives the first dev SIGNAL (E013)
- **Context:** E013 (B11, FOMC statement-day long EUR/USD, dev, 1 trial)
- **Observation:** the first SIGNAL in 227 dev trials came from a pre-registered, published event mechanism at a liquid hour (entry spread 0.2 pips), not from time-of-day scans. The margin is thin (CI lower 2.7 pips, p 0.029) and per-meeting dispersion is high (SD 75 pips, one +248-pip meeting).
- **Evidence label:** [EXP]
- **Lesson:** event mechanisms with a published basis and low cost are the better line. A dev SIGNAL with ~47 events is fragile; val (~20 events) has low power, so the val rule must stay exactly as pre-registered and a val miss closes B11 on our data.
- **Action:** B11v (val only, same rule, 1 trial) ranked next. Pipeline lesson from phase 1: fetch event calendars on the runner and validate them (counts per year, cancelled/unscheduled flags) before any price data are touched.

### 2026-11-08: A dev SIGNAL on ~47 events does not survive a 20-event val test (E014)
- **Context:** E014 (B11v, val confirmation of E013, 1 trial)
- **Observation:** val mean +19.99 pips (dev +21.28) but CI (-9.53, 51.02), p 0.115 -> NONE. The pre-registered power note predicted val could only confirm a mean of ~35+ pips.
- **Evidence label:** [EXP]
- **Lesson:** for rare events (8/yr) the dev/val split cannot confirm effects of the published size; a similar point estimate is not a confirmation. Before pre-registering an event test, check that val has enough events to confirm the dev-sized effect, or choose events that occur more often (e.g. monthly releases).
- **Action:** B11 closed (rejected_hypotheses, "not confirmed"). Any further FOMC test would need the locked OOS block and a human decision; not requested since the LEAD definition was not met.

### 2026-11-08: bls.gov refuses automated requests from the GitHub runner (E015 phase 1)
- **Context:** E015 (B12) phase 1, run 42484931936
- **Observation:** the BLS Employment Situation archive index returned HTTP 403 "Access Denied" to a self-identified research script.
- **Evidence label:** [EXP]
- **Lesson:** check before pre-registering that a data source permits automated access from the runner (or offers an official API). A 403 from the source is a stop, not something to engineer around.
- **Action:** B12 blocked pending a sanctioned source (e.g. FRED API key secret, human-supplied official file). E015 kept preregistered, 0 trials.

### 2026-11-08 R027: an in-session 200 does not prove the runner can fetch
- **Context:** E016 (B13) phase 1, run 42500439921
- **Observation:** the CME settlement PDF opened from this workspace in R026 (HTTP 200), but all three CME URLs timed out (60 s, no HTTP answer) from the GitHub runner.
- **Evidence label:** [EXP]
- **Lesson:** source-access checks must be made from the runner's network, not this workspace. Fetch scripts should retry transport errors with a longer timeout (never refusals) and record per-attempt statuses.
- **Action:** one re-fetch queued with retries; a second failure blocks B13 (stop rule written before the result).

### 2026-11-08 R028: cmegroup.com does not answer the GitHub runner (E016 blocked)
- **Context:** E016 (B13) phase-1 re-fetch, run 42504753112
- **Observation:** with a 120 s timeout and 3 attempts per URL, all three official CME pages again gave no HTTP answer to the runner.
  Two of the last three event/calendar items (B12 bls.gov 403, B13 cmegroup.com timeouts) are now blocked on source access, not on data.
- **Evidence label:** [EXP]
- **Lesson:** official US agency/exchange sites often block or silently drop cloud-runner traffic. When refilling the backlog, prefer
  tests whose inputs are already in the repo (price data, committed calendars) or whose source has a documented API; flag any new
  external source as an access risk before pre-registration.
- **Action:** B13 blocked (0 trials). Next ready item B14 (home-hours depreciation, val only) needs no external source.

### 2026-11-08 R030: exits next to the 17:00 NY roll are expensive (E017)
- **Context:** E017 (B14) val, US leg exit at the 16:59 NY bar.
- **Observation:** median spread at 16:59 NY was 3.0 pips vs 0.3 at 03:00, 07:59 and 12:00 NY; a +2.18-pip mid mean became -0.38 at SPEC 4.
  The mid mean also rested on few large days (hit 0.516, binomial p 0.45).
- **Evidence label:** [EXP]
- **Lesson:** do not place entries or exits within the last minutes before the 17:00 NY roll; pre-register exits at or before 16:45 NY
  (or after the roll has normalised) and check the spread at every fixed timestamp in pre-registration, not after. A positive mean with a
  ~0.5 hit rate is a fat-tail effect, not a steady drift.
- **Action:** B14 closed. Backlog has no `ready` items -> next run refills.

### 2026-11-08 R033: no round-number stop cascades in 2015-2020 EUR/USD (E018)
- **Context:** E018 (B15) dev, first crossing of 00/50 levels per trading date, 60-minute continuation.
- **Observation:** mean -0.128 pips, hit 0.488 (n 2143); no horizon (15/60/120 min) positive; only 2015 positive by year. Control
  levels (23/73) had a mean of -0.803 with CI below 0, so after any first level crossing the mid tended to drift back slightly.
- **Evidence label:** [EXP]
- **Lesson:** a 1990s dealer-order mechanism (Osler) did not survive into the modern electronic EUR/USD market at the 1-pip bar. A
  descriptive control result (mild reversal after arbitrary level crossings) is not evidence; it needs its own pre-registration and fresh data.
- **Action:** B15 closed. Next ready item B16 (12-month TSMOM, daily hold, dev).

### 2026-11-09 R035: single-pair 12-month TSMOM has no daily edge on 2016-2020 EUR/USD (E019)
- **Context:** E019 (B16) dev, sign of the 252-trading-date 16:00 NY mid change, held 16:00 -> 16:00 NY next trading date.
- **Observation:** mean -0.644 pips/day, CI (-3.196, 1.978), t p 0.678 (n 1292); short days -1.516, long days +0.475; buy-and-hold over
  the same days +1.06. Only 77 round trips, so costs were small (SPEC 4 net -0.674/day); the failure is in the signal, not the costs.
- **Evidence label:** [EXP]
- **Lesson:** a portfolio-level published premium (58 futures, decades) does not transfer to one pair over five test years at a 1-pip/day
  bar; the CI half-width (~2.6 pips/day) was close to the pre-registered power note. Daily-horizon tests on one pair need either a large
  expected effect or a longer sample than dev offers.
- **Action:** B16 closed. Backlog has no `ready` items -> next run refills.

### 2026-11-09 R038: no weekend-gap reversal in 2015-2020 EUR/USD (E020)
- **Context:** E020 (B17) dev, fade weekends with |Fri 16:00 -> Sun 20:00 NY gap| > rolling p67 of 26 weekends, exit Mon 16:00 NY.
- **Observation:** n 90, mean -1.574 pips, median -7.425, hit 0.378, CI (-12.699, 7.03), t p 0.627. Descriptive: Sun 17:00-20:00 NY
  move against the gap -6.41 (CI excludes 0), Tue exit -12.743: large gaps tended to extend, not reverse. SPEC 4 net -2.108.
- **Evidence label:** [EXP]
- **Lesson:** a spot-FX weekend-overreaction result from a multi-currency study did not transfer to modern EUR/USD; with ~90 events per
  dev block, weekend-conditioned tests can only detect effects of ~10 pips. The extension reading is post-hoc and not evidence.
- **Action:** B17 closed. Next ready item B18 (next-session reversal after a large daily move, dev).

### 2026-11-09 R040: no next-session reversal after large daily moves in 2015-2020 EUR/USD (E021)
- **Context:** E021 (B18) dev, fade non-Friday dates with |16:00 -> 16:00 NY move| > rolling p80 of 60 valid dates, 20:00 NY D -> 10:45 NY next trading date.
- **Observation:** n 229, mean -2.55 pips, median -0.5, hit 0.493, CI (-7.097, 4.167), t p 0.776. Control (non-large dates) -0.415.
  Up moves +6.625, down moves -12.133 signed (mirrors the dev downtrend; post-hoc). SPEC 4 net -3.041.
- **Evidence label:** [EXP]
- **Lesson:** the 1988-2003 currency-futures intraday reversal after large 1-day returns did not transfer to 2015-2020 EUR/USD spot.
  Third consecutive multi-day / event-conditioned reversal or momentum idea (E019 TSMOM, E020 weekend gap, E021 large-day reversal)
  to come back NONE; dev SEs of 2.5-5 pips per event mean only large daily-horizon effects are detectable on one pair.
- **Action:** B18 closed. Backlog has no `ready` items -> next run refills.

### 2026-11-09 R043: pre-ECB-fix short on high-vol dates gives a marginal dev SIGNAL (E022)
- **Context:** E022 (B19) dev, short EUR/USD 02:00 -> 08:15 NY on dates whose prior trading-date mid range > rolling p67 of 60 valid dates.
- **Observation:** n 473, mean +3.646 pips, hit 0.535, CI (0.011, 7.751), t p 0.0133 -> SIGNAL. Control normal dates +1.731 (CI incl 0),
  all dates +2.339 (CI excludes 0). 2015-2016 carry much of it; 2018 negative. SPEC 4 net +3.139, x1.5 +2.886.
- **Evidence label:** [EXP]
- **Lesson:** first dev SIGNAL after a long run of NONE/WEAK, but marginal (CI lower 0.011) after ~236 trials; the vol-state
  conditioning is not shown to add to an unconditional European-morning USD-up drift. Treat as a hypothesis for val, not a finding.
- **Action:** B19 done; B19v (val confirmation, rule unchanged) queued ahead of B20.

### 2026-11-09 R045: the marginal pre-ECB-fix dev SIGNAL does not confirm on val (E023)
- **Context:** E023 (B19v), val confirmation of E022 with the rule unchanged and a val-only burn-in.
- **Observation:** n 204, mean +1.197 pips, median -2.875, hit 0.471, CI (-3.144, 5.919), t p 0.304 -> NONE. Normal val dates +1.15,
  all val dates +1.167: the high-vol conditioning adds nothing. Dev weekday pattern did not repeat.
- **Evidence label:** [EXP]
- **Lesson:** a dev SIGNAL with CI lower bound near 0 after ~236 trials was chance-sized, as cautioned in R043. The val step did its
  job. Any residual European-morning USD-up drift is ~1 pip, below costs-robust size and already seen on both dev and val.
- **Action:** B19 line closed (E022 + E023 in rejected_hypotheses.md). Next: B20 (dev).

### 2026-11-09 R047: post-London-fix long on high-vol dates gives a dev SIGNAL (E024)
- **Context:** E024 (B20) dev, long EUR/USD 11:05 -> 16:00 NY on dates whose prior trading-date mid range > rolling p67 of 60 valid dates.
- **Observation:** n 472, mean +2.983 pips, hit 0.534, CI (0.566, 4.847), t p 0.0053 -> SIGNAL. Control normal dates +0.901 (CI incl 0),
  all dates +1.562 (CI excludes 0). Excluding 12 FOMC days +3.143. 2018-2019 negative. SPEC 4 net +2.515, x1.5 +2.281.
- **Evidence label:** [EXP]
- **Lesson:** second dev SIGNAL from the same vol-state condition (after E022, which failed val in E023). Clearer than E022, but the
  conditioning is again not shown to add to an unconditional drift, and two of six years are negative. Val decides.
- **Action:** B20 done; B20v (val confirmation, rule unchanged) added as the top `ready` item.

### 2026-11-09 R049: the post-London-fix dev SIGNAL does not confirm on val either (E025)
- **Context:** E025 (B20v), val confirmation of E024 with the rule unchanged and a val-only burn-in.
- **Observation:** n 204, mean +0.582 pips, median 0.575, hit 0.510, CI (-1.992, 3.14), t p 0.369 -> NONE. Normal val dates -0.053,
  all val dates +0.172, excl FOMC -0.298. x1.5 net -0.197.
- **Evidence label:** [EXP]
- **Lesson:** both vol-state-conditioned fix-window dev SIGNALs (E022, E024) failed val. With ~238 trials, dev SIGNALs whose own
  normal-date control is not clearly weaker should be expected to fail val; the prior-day range condition has shown no incremental value.
- **Action:** B20 line closed (E024 + E025 in rejected_hypotheses.md). Backlog has no `ready` item -> refill next.

### 2026-11-09 R052: no continuation after large 08:30 NY moves (E026)
- **Context:** E026 (B21), calendar-free test of the order-flow continuation mechanism after US 08:30 NY releases, dev only.
- **Observation:** n 169, mean -0.42 pips, CI (-5.278, 2.488), t p 0.564 -> NONE; non-event control -0.465; p80/p95 and other horizons
  (descriptive) also not positive. SPEC 4 net -0.896.
- **Evidence label:** [EXP]
- **Lesson:** published order-flow incorporation of news (Evans-Lyons, Love-Payne) does not translate into a tradable 2-hour drift after
  the first 15 minutes of the 08:30 NY window on 2015-2020 EUR/USD. Papers that describe a mechanism without a stated horizon have
  produced NONE repeatedly; prefer items whose source states a tradable horizon.
- **Action:** B21 closed (rejected_hypotheses.md). B22 is the next `ready` item.

### 2026-11-09 R054: no London-open intraday momentum into the pre-fix half hour (E027)
- **Context:** E027 (B22), loose EUR/USD analogue of exchange-session intraday momentum (Elaut et al. 2018, RUB/USD), dev only.
- **Observation:** n 1551, mean -0.008 pips, CI (-0.553, 0.455), t p 0.511 -> NONE; slope of last half hour on r1 insignificant;
  first-hour variant and |r1| terciles (descriptive) not positive. SPEC 4 net -0.46.
- **Evidence label:** [EXP]
- **Lesson:** exchange open/close mechanisms (overnight inventory aversion) do not transfer to 24-hour EUR/USD via a London-session
  proxy. With n ~1,500 the CI is tight (+/-0.5 pip), so this is a clean null, not a power problem. Prefer hypotheses whose mechanism
  exists in the spot FX market itself.
- **Action:** B22 closed (rejected_hypotheses.md). No `ready` item -> refill next.

### 2026-11-09 R057: no real-time intraday continuation on overreaction days (E028)
- **Context:** E028 (B23), real-time version of Caporale & Plastun (2019) overreaction-day continuation, dev only.
- **Observation:** n 74, mean +1.061 pips, CI (-5.625, 8.569), t p 0.390 -> NONE; non-event long control +1.108; k 1.5 / 2.5
  (descriptive) not positive. SPEC 4 net +0.507.
- **Evidence label:** [EXP]
- **Lesson:** rare-event conditioning (2-SD days, ~12 events a year) gives SE ~4 pips on dev; only effects of ~+8 pips per event can
  pass the rule. Tail-day hypotheses need a much larger expected effect, or a longer sample, to be worth a trial. A subset split that
  looks good (up-moves) mirrors the unconditional afternoon drift and is not a new hypothesis.
- **Action:** B23 closed (rejected_hypotheses.md). B24 (val only) is the next `ready` item.

### 2026-11-10 R059: a roll-hour entry can make a test untestable (E029)
- **Context:** E029 (B24), val-only fade of the 17:05 -> 02:00 NY overnight session after a 2-SD open-to-close day.
- **Observation:** 34 events, but 19 were skipped by the pre-registered 2.0-pip entry-spread cap at 17:05 NY (median entry spread of
  events 3.6 pips) and 9 were Fridays -> 4 tested -> insufficient sample -> NONE.
- **Evidence label:** [EXP]
- **Lesson:** entries within ~10 minutes of the 17:00 NY roll hit the daily spread widening, and more so after large-move days. Before
  pre-registering any test that enters near the roll, check the entry-spread distribution on the **dev** block (descriptive, no
  returns) and size the power note on events that pass the spread cap, not on raw events.
- **Action:** B24 closed (rejected_hypotheses.md, as untestable at this entry, not as a rejected effect). Refill next.

### 2026-11-10 R062: a USD/JPY calendar effect did not carry to EUR/USD (E030)
- **Context:** E030 (B25), short EUR/USD into the Tokyo fix on gotobi dates, dev.
- **Observation:** gotobi mean +0.180 pips vs non-gotobi control +0.411 (n 458 / 1097); NONE. Only the month-end gotobi subset was
  positive (n 72, +2.639, CI includes 0), read post-hoc.
- **Evidence label:** [EXP]
- **Lesson:** order-flow effects documented in USD/JPY (gotobi dollar demand from Japanese importers) are not visible in the EUR/USD
  USD leg at a size that clears costs. Treat cross-pair transfers of Tokyo-fix mechanisms as low-prior. Month-end subsets keep
  appearing post-hoc (E007, E030); they stay exploratory unless pre-registered on fresh data with a human decision.
- **Action:** B25 closed (rejected_hypotheses.md). B26 (post-fix, gotobi) is next; its prior is lowered by this result, but its
  pre-registered rule is unchanged.

### 2026-11-10 R064: a calendar subset that matches its control adds nothing (E031)
- **Context:** E031 (B26), long EUR/USD in the hour after the Tokyo fix on gotobi dates, dev.
- **Observation:** gotobi mean +0.799 pips (WEAK) vs non-gotobi control +0.778 (n 460 / 1096); difference +0.021.
- **Evidence label:** [EXP]
- **Lesson:** when a parent effect is already present on all dates (E011 post-fix, WEAK), a subset test mostly re-measures the parent
  at lower power. Pre-registered subset tests should report the subset-minus-control difference as a descriptive check (done here),
  and future refills should prefer mechanisms that predict a *difference* from the control, or a new signal, over date restrictions
  of a known WEAK effect.
- **Action:** B26 closed (rejected_hypotheses.md); gotobi Tokyo-fix line closed on dev. Refill next.

### 2026-11-10 R067: dev hourly cells summed into a window did not carry over to val (E032)
- **Context:** E032 (B27), long EUR/USD over the KMW post-Tokyo window 20:55 -> 02:00 NY, val only (dev contaminated by E009 cells).
- **Observation:** the E009 dev cells implied about +1.2 pips; val gave -0.534 (n 636, CI (-1.606, 0.669)), NONE.
- **Evidence label:** [EXP]
- **Lesson:** a window built by summing small, individually insignificant dev hour cells (plus a published effect from an earlier
  sample) is a weak prior. The post-Tokyo-fix reversal now has: dev first hour WEAK (E011), gotobi subsets NONE/WEAK (E030/E031),
  val full window NONE (E032). Further Tokyo-fix windows on dev or val would be specification search on a closed line.
- **Action:** B27 closed (rejected_hypotheses.md). Tokyo-fix line closed on dev and val. Refill next.

### 2026-11-10 R070: Dukascopy daily volume does not condition next-day EUR/USD returns (E033)
- **Context:** E033 (B28+B29), dev, next-day reversal after low unexpected volume and continuation after high unexpected volume,
  20:00 NY D -> 16:55 NY D+1, 2 trials.
- **Observation:** low-UV reversal -2.034 pips (n 426), high-UV continuation -0.213 (n 391), both NONE; all-dates reversal control
  -0.417. UV correlates with the daily range (0.275), so it mostly re-measures volatility. Per-event SD 52-61 pips.
- **Evidence label:** [EXP]
- **Lesson:** daily-hold signals on EUR/USD need effects of ~4-5 pips per event to be detectable on dev (SE ~2.5-3 pips), which
  published daily-frequency FX effects rarely reach. This is the fourth daily-frequency reversal/momentum idea to come back NONE
  (E019, E020, E021, E033). Future refills should prefer intraday windows (lower SD) or mechanisms with a stated effect size that
  clears the power bar.
- **Action:** B28 and B29 closed (rejected_hypotheses.md). Refill next.

### 2026-11-10 R073: month-end equity-hedging signal is NONE on dev; strong post-hoc cells are not leads (E034)
- **Context:** E034 (B30), dev, -sign(EU50 minus US500 month-to-date return) into the month-end 16:00 London fix, 2 windows, n 71.
- **Observation:** HOUR +1.731, DAY +3.354 pips, both NONE and both below unconditional long EUR/USD (+3.076 / +12.501). The
  descriptive US-only leg on the DAY window is +23.082 (t p 0.0001) but it was one of ~12 descriptive cells per window and shares
  most of its sign with the unconditional long (US equities rose in most dev months).
- **Evidence label:** [EXP]
- **Lesson:** with n ~70 events, descriptive cells will regularly show p < 0.01 by chance and through overlap with drift. A refill may
  pre-register such a cell only on val (dev is used), only against the unconditional-long control, and counted as a new trial; the
  val month-end sample (~29) makes that low power (lesson E014). Month-end/fix lines now: E007 pre/post-fix (parked/NONE), E034 NONE.
- **Action:** B30 closed, B31 closed unearned (rejected_hypotheses.md). Refill next.

### 2026-11-10 R076: daily overnight move does not reverse intraday; the 20-date smoothed overnight fade is a dev SIGNAL (E035)
- **Observation:** B32 (-sign of the 17:05 -> 07:00 NY move, hold 07:00 -> 16:55 NY) -0.285 pips, NONE, slope about 0. B33
  (-sign of the 20-date sum of overnight moves) +2.695 pips, CI (0.47, 5.027), t p 0.0093, SIGNAL; SPEC 4 net +2.047, x1.5 +1.723.
  B33 is front-loaded (2015 +8.9; 2019-2020 below +1) and agrees with B32 on only ~half of dates.
- **Evidence label:** [EXP]
- **Lesson:** the fourth dev SIGNAL of the project; all three earlier ones (E013, E022, E024) returned NONE on val
  (E014, E023, E025). With ~252 trials, a single p 0.009 is
  expected by chance; treat val (B34) as the test and do not tune the window, tercile or hold on dev. Smoothed-signal arms can pass
  where the raw daily signal is flat, so the pre-registered pairing of raw + smoothed arms was worth its extra trial.
- **Action:** B32 closed (rejected_hypotheses.md). B34 now `ready`: B33 arm unchanged on val, 1 val trial, p < 0.05.

### 2026-11-10 R078: the smoothed overnight -> intraday fade does not confirm on val (E036)
- **Context:** E036 (B34), val confirmation of E035/B33 with the rule unchanged (p < 0.05 for 1 trial) and a val-only O20 burn-in.
- **Observation:** n 616, mean +0.193 pips, median -2.3, hit 0.466, CI (-2.683, 3.23), t p 0.456 -> NONE; SPEC 4 net -0.492.
  Unconditional long -0.803; B32 daily arm on val +0.138 (not a trial). High-|O20| tercile +5.664 on val (+4.304 on dev), low and mid
  negative: descriptive only.
- **Evidence label:** [EXP]
- **Lesson:** all four dev SIGNALs so far (E013, E022, E024, E035) failed val (E014, E023, E025, E036). With ~253 trials, single dev
  SIGNALs at p ~0.01 should be treated as chance until val; the dev->val gate is doing its job. Front-loaded dev effects (2015-heavy,
  fading by 2019-2020) have been a reliable warning sign of a val failure.
- **Action:** B33/B34 line closed (E035 + E036 in rejected_hypotheses.md). A high-|O20|-only variant is not tested on val; it would
  need fresh data, its own pre-registration and a human decision. Next: backlog refill.

### 2026-11-10 R081: relative equity performance does not predict next-day EUR/USD (E037)
- **Context:** E037 (B35 daily, B36 20-date), lagged extension of Hau-Rey (2006) relative-equity rebalancing, dev only, 2 trials.
- **Observation:** B35 n 1509, +1.268 pips, CI (-1.411, 3.942), t p 0.191 -> NONE; B36 n 1482, -0.88, CI (-3.418, 1.868) -> NONE.
  Contemporaneous corr(S1, EUR/USD same 16:00 -> 16:00 day) -0.228, the published sign. Index data gate ok (1.8% missing).
- **Evidence label:** [EXP]
- **Lesson:** a published contemporaneous FX-equity relation reproduced in our data does not imply a tradable lag: the flow appears
  to be absorbed the same day. For future "lagged extension" items, expect NONE unless the paper itself reports a lagged effect.
- **Action:** B35/B36 closed (rejected_hypotheses.md), B37 closed unearned. Next: backlog refill.

### 2026-11-11 R084: intraday momentum into the 17:00 NY roll is real but sub-cost on EUR/USD spot (E038)
- **Context:** E038 (B38), Baltussen et al. (2021) intraday momentum with the 17:00 NY spot roll as the anchor, dev only, 1 trial.
- **Observation:** n 1542, sign(17:00 -> 16:25 NY) x (16:25 -> 16:55 NY) +0.255 pips, CI (0.023, 0.501), t p 0.018, binomial p
  0.069 -> WEAK. SD of the 30-minute target 4.776 pips; SPEC 4 net -0.425, x1.5 -0.765.
- **Evidence label:** [EXP]
- **Lesson:** the power note was right: with a ~5-pip SD target window, even a detectable effect is a fraction of a pip. Short
  (<= 30 min) target windows late in the NY session cannot clear a 1-pip bar or SPEC 4 costs unless the effect is an order of
  magnitude larger than published futures effects. Future refills should prefer windows whose SD is large relative to costs.
- **Action:** B38 closed WEAK (rejected_hypotheses.md), B39 closed unearned. EDT / mid-tercile slices are post-hoc and not re-tested.
  Next: backlog refill.

### 2026-11-11 R087: an EUR/USD proxy for a bond-market shock carries no lagged edge (E039)
- **Context:** E039 (B40/B41), Krohn-Vala-Uthemann-Yang (2025) Treasury-auction demand shock, proxied by EUR/USD's own move in the
  auction window, dev only, 2 trials.
- **Observation:** both arms NONE (10-date +1.426 pips, CI (-11.651, 11.979); 1-date +1.655, CI (-3.106, 7.394)). Where the Treasury
  CFD exists (2019-2020), the EUR/USD window sign agreed with the CFD sign only 59% of the time.
- **Evidence label:** [EXP]
- **Lesson:** a 20-minute FX move around a bond event is mostly FX noise, not the bond shock; when a paper's signal lives in another
  market, a proxy built from EUR/USD itself dilutes it close to a coin flip. Also, a multi-day hold has an SD (~176 pips here) that
  needs a far larger effect than a 1-pip bar to show up with ~430 events. Future refills should either get the source-market signal
  over the full dev span or skip the idea.
- **Action:** B40/B41 closed NONE (rejected_hypotheses.md), B42 closed unearned. Long-tenor slice is post-hoc and not re-tested.
  Next: backlog refill.

### 2026-11-11 R090: FOMC-event tests on ~47 dev meetings cannot detect pip-scale effects (E040)
- **Context:** E040 (B43), post-FOMC reversal of the pre-statement drift in the 12-24 h window (Lee & Wang 2025, abstract only),
  dev only, 1 trial.
- **Observation:** NONE (n 47, +2.623 pips, CI (-14.684, 21.44), t p 0.3863); slope of the t+1 return on the drift is positive
  (+0.151, p 0.49), not a reversal; the non-FOMC Wednesday control (+5.093, n 263) is no different.
- **Evidence label:** [EXP]
- **Lesson:** with a 12-hour target SD of ~62 pips and one event per six weeks, the CI half-width is ~18 pips; only an effect an order
  of magnitude above the 1-pip bar is detectable. Further FOMC-window ideas on dev (E013, E040 already used) should be skipped unless
  the expected effect is > 20 pips, and the 48-meeting sample is now used twice.
- **Action:** B43 closed NONE (rejected_hypotheses.md), B44 closed unearned. Year and sign subsets are post-hoc and not re-tested.
  Next: B45.

### 2026-11-11 R092: a near-miss NONE stays NONE; one strong year can carry a daily mean (E041)
- **Context:** E041 (B45), lagged daily WTI return -> next-day EUR/USD (Ferraro-Rogoff-Rossi, EUR extension), dev only, 1 trial.
- **Observation:** NONE (n 1519, +2.306 pips, block-20 CI (-0.513, 5.184), t p 0.0555). 2015 alone is +11.066; the other five years
  range -3.61 to +2.859. Contemporaneous corr(O, EUR/USD) only 0.0405. High-|O| tercile +5.949 (CI lower > 0) is a post-hoc slice.
- **Evidence label:** [EXP]
- **Lesson:** a result just outside both bars is not WEAK and earns no val trial. With ~260 registered trials a p of 0.0555 is
  expected noise. Check by-year concentration before reading a daily-mean near miss as "promising"; a single regime year (2015 oil
  collapse) can produce it.
- **Action:** B45 closed NONE (rejected_hypotheses.md). No dev re-test with |O| filters, other lags or Brent. Next: backlog refill.

### 2026-11-11 R095: a strong same-day co-move does not imply a next-day lag (E042)
- **Context:** E042 (B46), lagged daily gold return -> next-day EUR/USD (Apergis 2014, EUR extension), dev only, 1 trial.
- **Observation:** NONE (n 1533, -1.407 pips, block-20 CI (-4.415, 0.939), t p 0.8352). Same-day corr(G, EUR/USD) 0.4026 but
  lagged corr 0.0058. With E041 (WTI, NONE) the two daily commodity-lag tests (gold-oil signal corr 0.0329) both found nothing.
- **Evidence label:** [EXP]
- **Lesson:** at daily frequency on dev, cross-asset information in USD-priced commodities is absorbed the same day. Lagged
  daily cross-market signals from papers on other currencies remain weak priors (lessons R081, R092); do not queue more of this
  family (silver, copper, other lags) without a new mechanism specific to EUR/USD.
- **Action:** B46 closed NONE (rejected_hypotheses.md); B47 closed unearned. No dev re-test with the opposite sign. Next: refill.

### 2026-11-11 R098: no 60-minute reversal after 5-minute EUR/USD jumps (E043)
- **Context:** E043 (B48), fade of 5-minute Lee-Mykland jumps (|L| > 5.395, |move| >= 5 pips), entry t+10, exit t+70 min, dev only, 1 trial.
- **Observation:** NONE (n 1896, -0.693 pips, date-cluster CI (-1.607, 0.251), t p 0.9238). The only reversal is inside the skipped
  t+5 -> t+10 bar (+0.491 pips, below spread-adjusted relevance); largest |L| tercile drifts on (-2.315).
- **Evidence label:** [EXP]
- **Lesson:** EUR/USD jumps are absorbed within about 5 minutes; with E026 and E028 (no continuation after big moves) there is no
  hour-scale post-move drift in either direction on dev. Equity-ETF jump results do not transfer to the deepest FX pair.
- **Action:** B48 closed NONE (rejected_hypotheses.md); B49 closed unearned. No re-test with other thresholds, holds, entry lags or the
  opposite sign. Next: refill.

### 2026-11-11 R101: daily realized skewness does not predict next-day EUR/USD (E044)
- **Context:** E044 (B50), sign of 5-min realized skewness on trading date D, hold 20:00 NY D -> 16:55 NY D+1, dev only, 1 trial.
- **Observation:** NONE (n 1238, -0.183 pips, block-20 CI (-3.845, 4.329), t p 0.5436). RS correlates 0.564 with the daily return.
- **Evidence label:** [EXP]
- **Lesson:** daily higher-moment signals on EUR/USD mostly re-encode the daily return sign, already null over this window (E033).
  Cross-sectional currency-factor papers remain weak priors for single-pair time-series tests (lessons R081, R092, R095).
- **Action:** B50 closed NONE (rejected_hypotheses.md); B51 closed unearned. No re-test with |RS| subsets, 1-min returns or the
  opposite sign. Next: refill.

### 2026-11-11 R104: rejected touches of round numbers do not reverse in EUR/USD (E045)
- **Context:** E045 (B52), fade the first rejected touch of a 00/50 level per trading date, 60-min hold, dev only, 1 trial, parent E018.
- **Observation:** NONE (n 1000, -0.71 pips, date-cluster CI (-1.878, 0.401), t p 0.8828). Control levels 23/73 with the same fade:
  +1.608, CI (0.421, 2.809) (descriptive).
- **Evidence label:** [EXP]
- **Lesson:** neither half of the Osler round-number story (E018 continuation, E045 reversal) shows on 2015-2020 1-minute mids. Round
  levels behave, if anything, worse for a fade than arbitrary levels; a significant control cell is not a hypothesis (lesson R076).
- **Action:** B52 closed NONE (rejected_hypotheses.md); B53 closed unearned. No re-test with other horizons, level steps, offsets or the
  continuation sign. Next: refill.

### 2026-11-12 R111: the FOMC even/odd-week cycle does not carry into daily EUR/USD (E046)
- **Context:** E046 (B54), long EUR/USD in FOMC-cycle weeks 2/4/6, short in -1/1/3/5, week 0 excluded, 20:00 NY -> 16:55 NY, dev, 1 trial.
- **Observation:** NONE (n 1281, +1.152 pips, block-20 CI (-2.517, 4.226), t p 0.2265). Week 0 long +4.218 (excluded, known
  statement-day effect); week 1 long -7.167 (descriptive).
- **Evidence label:** [EXP]
- **Lesson:** an equity calendar anomaly mapped to a single FX pair with an assumed sign is a weak prior; with daily SD ~55 pips a
  ~1 pip mean is far below detectability. Extreme single-week cells are post-hoc (lesson R076).
- **Action:** B54 closed NONE (rejected_hypotheses.md); B55 closed unearned. No re-test with single weeks, lags, holds or the
  opposite sign. Next: refill.

### 2026-11-12 R126: previous-day pivot R1/S1 first touches do not continue in EUR/USD (E047)
- **Context:** E047 (B56), long after the first R1 touch / short after the first S1 touch per UTC date, entry t+1 min, 120-min hold, dev, 1 trial.
- **Observation:** NONE (n 1270, -0.187 pips, date-cluster CI (-1.588, 1.181), t p 0.6078). Fade direction +0.187 (reported only);
  +-0.0023 control levels -0.212 / -0.962 (descriptive).
- **Evidence label:** [EXP]
- **Lesson:** a student-essay result on a short window (the thesis-period subset, +2.359, n 116) is a weak prior; across 6 dev years
  pivot levels behave like arbitrary levels. Together with E018/E045 (round numbers) this closes the price-level touch family on dev.
- **Action:** B56 closed NONE (rejected_hypotheses.md); B57 closed unearned. No re-test with R2/S2/P, other holds, lags or the fade
  sign. Next: refill.

### 2026-11-14 R155: 1h swing-level breakouts with a 5m retest entry do not continue in EUR/USD (E048)
- **Context:** E048 (B58, human-directed), 1h close beyond the previous-24-clock-hour high/low (07:00 London - 12:00 NY), entry at the
  first 5m break-and-retest within 120 min, 60-min hold, dev, 1 trial.
- **Observation:** NONE (n 372, -0.744 pips, date-cluster CI (-2.614, 1.137), t p 0.7897). Entering at the breakout close without a
  retest +0.312 (descriptive, n 906); SPEC 4 net -1.201 for the tested rule.
- **Evidence label:** [EXP]
- **Lesson:** consistent with the low prior (Neely-Weller 2011, Asian-range breakout E004): the practitioner break-and-retest filter
  selects fewer trades but no better ones. Together with E018/E045/E047 (price-level touches), level-based continuation on EUR/USD
  1m data shows nothing on dev.
- **Action:** B58 closed NONE (rejected_hypotheses.md); B58v closed unearned. No re-test with other look-backs, retest tolerances,
  windows, holds or the no-retest variant. Next: B59.

### 2026-11-14 R157: 1h/30m/15m EMA20 alignment with a 5m EMA20-cross trigger has no EUR/USD edge (E049)
- **Context:** E049 (B59, human-directed), long (short) when the last completed 1h, 30m and 15m closes are all above (below) their
  EMA20 and a 5m bar closing in [07:00 London, 12:00 NY) crosses its EMA20 in that direction, 60-min hold, non-overlapping, dev, 1 trial.
- **Observation:** NONE (n 5317, +0.216 pips, date-cluster CI (-0.156, 0.599), t p 0.1469). Unaligned 5m cross -0.286 (descriptive);
  10m trigger +0.198; SPEC 4 net -0.256 for the tested rule.
- **Evidence label:** [EXP]
- **Lesson:** a large, precise sample puts the multi-timeframe trend filter well below the 1-pip bar and below costs. With E048 (break
  and retest) both human-directed practitioner rules are NONE on dev, consistent with the low prior for technical rules in developed FX
  (Neely-Weller 2011). A sub-pip lift of a filter over its unfiltered control is not a reason to search nearby settings (lesson R076).
- **Action:** B59 closed NONE (rejected_hypotheses.md); B59v closed unearned. No re-test with other EMA lengths, timeframes, triggers,
  windows, holds, one leg, or as a filter on B58. Next: backlog refill.

### 2026-11-16 R210: a walk-forward Markov switching expected-return rule has no daily EUR/USD edge on 2016-2020 (E050)
- **Context:** E050 (B60), long (short) at 16:00 NY when the 8-day expected return of a 2-state Markov switching model (switching
  mean and variance, walk-forward, refit every 21 trading dates) is positive (negative), 1-day hold, dev, 1 trial.
- **Observation:** NONE (n 1290, -1.106 pips, block-20 CI (-3.478, 1.441), t p 0.7853). Only 19 round trips; short days -2.588,
  long days -0.0 (descriptive); same sign as E019 TSMOM on the same dates.
- **Evidence label:** [EXP]
- **Lesson:** a regime filter on daily returns collapses into a slow trend position; on 2016-2020 EUR/USD such positions lose
  (E019, E050). A published 1982-2005 out-of-sample cost-adjusted rule is not enough prior to expect an edge in a recent sample.
- **Action:** B60 closed NONE (rejected_hypotheses.md); B61 closed unearned. No re-test with 3 states, other horizons, refit
  intervals, interest-differential excess returns or one leg. Next: backlog refill.

### 2026-11-16 R213: a walk-forward random forest on 10 lagged daily returns has no detectable daily EUR/USD edge on 2016-2020 (E051)
- **Context:** E051 (B62), long (short) at 16:00 NY when a 51-tree random forest on the 10 latest daily 16:00 NY log returns
  (walk-forward, refit every 21 trading dates) gives P(up) > 0.5 (< 0.5), 1-day hold, dev, 1 trial.
- **Observation:** NONE (n 1241, +1.953 pips, block-20 CI (-1.244, 4.581), t p 0.0852). Feature importances flat across lags
  (0.091-0.106); one negative year (2017 -3.093), 2019 +6.641 (descriptive).
- **Evidence label:** [EXP]
- **Lesson:** with daily SD ~50 pips and ~1,250 days, a 2-pip daily mean is below the detection limit; a positive point estimate
  under NONE is not a reason to tune trees, lags or thresholds (rule 7, lesson R076). Published 2009-2010 ML hit rates do not carry
  a detectable edge into 2016-2020.
- **Action:** B62 closed NONE (rejected_hypotheses.md); B63 closed unearned. No re-test with other tree or lag counts, refit
  intervals, probability thresholds, other classifiers or one leg. Next: backlog refill.
### 2026-11-20 R309: lagged daily Bitcoin returns have no detectable next-day EUR/USD edge on 2017-2020 (E052)
- **Context:** E052 (B64), long (short) EUR/USD 16:00 NY D -> 16:00 NY next trading date when BTC/USD rose (fell) over the prior
  16:00 NY -> 16:00 NY D interval, dev 2017-05-09..2020-12-31, 1 trial (Feng & Zhang JIMF 2023, EUR row).
- **Observation:** NONE (n 911, +2.278 pips, block-20 CI (-0.674, 5.176), t p 0.0779). Descriptive: Tue-Fri +3.007 (t p 0.0462,
  CI includes 0), Mondays -0.788; buy-and-hold same dates +1.123; one negative year (2017 -3.004).
- **Evidence label:** [EXP]
- **Lesson:** a published gross EUR-specific OOS edge of ~51.8% direction-of-change (~1-1.5 pips/day) cannot be detected in ~900
  dev days (SE ~1.6 pips), exactly as the pre-registration predicted. Positive point estimates under NONE recur (E051, E052) and partly
  reflect long-skew in an up-drifting sample; they are not reasons to test descriptive subsets (Tue-Fri, high |B|) post hoc
  (rule 7, lesson R076). Cross-market daily signals with published edges below ~3 pips/day are low-value items on our sample sizes.
- **Action:** B64 closed NONE (rejected_hypotheses.md); B65 closed unearned. No re-test with day-of-week subsets, |B| thresholds,
  other lags, other crypto or other hold times. Next: backlog refill.
### 2026-12-17 R812: the raw-data cache is not durable storage
- **Context:** research-batch run 50139002963 (E053), the first batch since 2026-11-20.
- **Observation:** the raw-data cache was not found and Dukascopy answered HTTP 403 to the fresh download; the experiment never ran.
- **Lesson:** after a gap between batches the cache may be gone and the source may refuse a re-download. The only known stored copy is
  the E001 artifact, which expires 2027-02-05. A 403 stays a stop (R024).
- **Action:** batches restore that artifact and verify it against the recorded quality report. A durable copy is needed before it expires.
### 2026-12-17 R813: fading 0.1% directional changes is positive gross but too small for costs (E053)
- **Context:** E053 (B66), fade of a 0.1% directional-change overshoot, exit at the opposite confirmation, dev entries
  2015-08-01..2020-12-31, 1 trial (Bakhach et al., results published gross of costs).
- **Observation:** WEAK (n 16594, +0.605 pips, date-cluster CI (0.404, 0.797), t 5.578). SPEC 4 net +0.093, costs x1.5 -0.163. Positive mean
  in all six years and both legs (descriptive).
- **Evidence label:** [EXP]
- **Lesson:** with thousands of trades, a tiny t-test p is easy to reach; the 1-pip bar and the x1.5 cost check decide. A high-turnover rule
  published gross of costs near 1 bp per trade should be expected to fail on costs. The hit rate (0.6474) comes from the exit shape.
- **Action:** B66 closed WEAK (rejected_hypotheses.md); B66v closed unearned. No re-test with other thresholds, OSV levels, exits, one leg,
  weekend exclusion or the trend sign. Next: backlog refill.
### 2026-12-19 R857: a published in-sample moving-average return did not carry over to later years (E054)
- **Context:** E054 (B67), FRAMA N = 131 daily trend rule, 16:00 NY hold, dev test dates 2016-2020, 1 trial (Gurrib & Elshareif 2016:
  24.53%/yr on 2000-2015, N chosen on the same data, no cost model).
- **Observation:** NONE (n 1290, -0.568 pips/day, block-20 CI (-3.235, 2.191), p 0.6577). SPEC 4 net -0.644, costs x1.5 -0.683.
- **Evidence label:** [EXP]
- **Lesson:** a large published return from a parameter picked on its own evaluation sample deserves a low prior, even when the size looks
  easy to detect. Such items are cheap to settle here because the claimed size is far above the detection limit; smaller effects are not.
- **Action:** B67 closed NONE (rejected_hypotheses.md); B67v closed unearned. No re-test with other N, W, split, bar close, one leg or the
  contrarian sign. Next: backlog refill.

### 2026-12-26 R943: a wide-payoff breakout rule needs far more trades than one block gives to detect a 1-2 pip edge (E055)
- **Context:** E055 (B68), H1 Bollinger squeeze breakout, 2 ATR stop, 3R target, dev entries 2015-02..2020-12, 1 trial (Al-murad, MQL5
  blog: about +0.3 pips/trade tuning, +2.7 holdout, spread only, no test).
- **Observation:** NONE (n 656, +2.112 pips/trade, date-cluster CI (-1.752, 6.029), p 0.1442; SD 50.925). SPEC 4 net +1.503, x1.5 +1.198.
- **Evidence label:** [EXP]
- **Lesson:** with per-trade SD near 50 pips, a few hundred trades leave a CI about 8 pips wide, so a rule of this shape can return
  a positive mean above the 1-pip bar and still be NONE. Future items with wide stop/target payoffs should state the detectable effect
  size at the expected trade count in their power note before being marked `ready`.
- **Action:** B68 closed NONE (rejected_hypotheses.md); B68v closed unearned. No re-test with other band, percentile, window, stop,
  target, time exit, gate removal, one leg or the fade sign. Next: backlog refill.
