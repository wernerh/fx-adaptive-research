# Agent decision log

Why each run chose what it did, and any judgement calls.

### 2026-11-07 R000
- **Decision:** first experiment is E001 (cost-free directional signal test), not a strategy backtest.
- **Reason:** cheapest way to test the core hypothesis; avoids tuning strategies on noise.
- **Decision:** added the unconditional benchmark to E001 after the literature review found documented time-of-day drift and fixing effects.
- **Decision:** default sessions anchored to local exchange clocks (Tokyo / London / New York), see SPEC 2.

### 2026-11-07 R001
- **Decision:** ran E001 via GitHub Actions; the workspace cannot reach Dukascopy and the user is away from their PC.
- **Decision:** applied the pre-registered rule exactly -> NONE. Did not run unregistered variants to find a positive result.
- **Decision:** deprioritised S002/S003 without formally rejecting them (statuses unchanged); their core premise is in rejected_hypotheses.md.

### 2026-11-07 R002
- **Decision:** ran E004 and E006 together (user request), both pre-registered and committed before the run (0a57f09).
- **Decision:** rejected S001 v0.1 and did not run val, per the rule.
- **Decision:** did NOT follow up the exploratory `lon_false_break_fade` 08:00-09:00 observation. It would be trial 23 on dev, chosen after seeing the data.
- **Recommendation for R003:** pivot away from session-price predictors. Candidates: (a) US data release reaction (S005; needs a historical calendar with timestamps); (b) time-of-day volatility timing for entry windows (predicting *when* to trade, not direction); (c) London-fix reversal (published mechanism, Krohn et al. 2024).

### 2026-11-07 R004 (unattended)
- **State:** no research-batch run queued or in progress; last batch (42395207715) already recorded in 7cc4427.
- **Decision:** took top `ready` backlog item B1 -> E007 London 4pm fix reversal, dev only, 4 trials. Pre-registered rule in experiments/2026-11-07_E007_london_fix_reversal/methodology.md, committed before the run.
- **Reason:** published mechanism (Krohn, Mueller & Whelan 2024; Evans 2018), a different information source from the three failed session-price tests, and data already available.

### 2026-11-07 R005 (unattended)
- **State:** research-batch run 42400981266 completed; outputs (0db6d13) not yet recorded -> Collect step.
- **Decision:** applied E007 rule exactly -> NONE on all 4 tests; B1v not queued. No lead; no notification.
- **Decision:** logged the wrong-sign month-end post-fix result as exploratory backlog B8, `parked` (not `ready`): post hoc, n=72, binomial n.s.

### 2026-11-07 R006 (unattended)
- **State:** no research-batch run queued or in progress; last batch (42400981266) already recorded in eece61e.
- **Decision:** took top `ready` backlog item B2 -> E008 volatility timing, dev only, 4 trials (2 predictors x 2 outcomes).
- **Judgement call (before any data):** decision statistic changed from the draft "IC of range/ATR vs |move|" to partial Spearman given prior ATR, because the random-walk test showed a shared-denominator bias (~+0.04). Rule is stricter (adds CI lower > 0). Recorded in methodology.md.

### 2026-11-07 R007 (unattended)
- **State:** research-batch run 42411061401 completed; outputs (0a4f98d) not yet recorded -> Collect step.
- **Decision:** applied E008 rule exactly -> NOT_USEFUL on all 4 tests; B2v not queued. No lead; no notification.
- **Next:** top `ready` backlog item is B3 (hourly return profile scan, exploratory, dev only).

### 2026-11-07 R008 (unattended)
- **State:** no research-batch run queued or in progress; last batch (42411061401) already recorded in 022a6c2.
- **Decision:** took top `ready` backlog item B3 -> E009 hourly return profile scan, exploratory, dev only, 192 cells (all counted as trials).
- **Rule fixed before data:** CANDIDATE needs |mean| >= 1 pip, bootstrap CI excluding 0, t p < 0.05/192 and sign p < 0.05; at most 3 candidates become val-only 1-trial backlog items. No lead can come from this scan alone.

### 2026-11-07 R009 (unattended)
- **State:** research-batch run 42420473476 completed; outputs (89082ec) not yet recorded -> Collect step.
- **Decision:** applied E009 rule exactly (re-checked from the JSON) -> CANDIDATES: Wed_ny_18, Thu_ny_18 (both long). Per the pre-registered follow-up rule, added B9/B10 (val only, 1 trial each) at the bottom of the backlog as `ready`; not re-ranked. Exploratory scan, so no lead; no notification.
- **Next:** top `ready` backlog item is B4 (ECB fix, dev).

### 2026-11-08 R010 (unattended)
- **State:** no research-batch run queued or in progress; last batch (42420473476) already recorded in 56295b1.
- **Decision:** took top `ready` backlog item B4 -> E010 ECB 14:15 CET fix reversal, dev only, 2 trials (pre short, post long), E007 rule with n_trials=2.
- **Noted before data:** post window contains 08:30 NY US releases on most days; a SIGNAL would need a release-day split at val before any lead claim.

### 2026-11-08 R011 (unattended)
- **State:** research-batch run 42429506649 completed; outputs (cda15e9) not yet recorded -> Collect step.
- **Decision:** applied E010 rule exactly -> WEAK overall (pre WEAK: +0.76 pips < 1.0 bar, p 0.53; post NONE). WEAK does not go to val; B4v not queued. No lead; no notification.
- **Next:** top `ready` backlog item is B5 (Tokyo fix, E011).

### 2026-11-08 R012 (unattended)
- **State:** no research-batch run queued or in progress; last batch (42429506649) already recorded in 03e47f7.
- **Decision:** took top `ready` backlog item B5 -> E011 Tokyo 09:55 JST fix reversal, dev only, 2 trials (pre short, post long), E007 rule with n_trials=2.
- **Added before data:** descriptive bid/ask cost check (median entry spread, net, net at costs x1.5), because B5 flags wider Asian-hours spreads. Not part of the decision rule. Gotobi-day subset deliberately not tested (would add trials).

### 2026-11-08 R013 (unattended)
- **State:** research-batch run 42438344654 completed; outputs (b985245) not yet recorded -> Collect step.
- **Decision:** applied E011 rule exactly -> WEAK overall (pre WEAK: +0.32 pips, CI includes 0, p 0.021; post WEAK: +0.79 pips < 1.0 bar despite CI > 0 and p 0.003). WEAK does not go to val; B5v not queued. No lead; no notification.
- **Judgement call:** descriptive post-window net (+0.48, x1.5 +0.32) is noted in knowledge but not used to re-rank or create a val item, because that would loosen the pre-registered size bar after seeing data.
- **Next:** top `ready` backlog item is B9 (NY 18:00 Wednesday drift, val only).

### 2026-11-08 R014 (unattended)
- **State:** no research-batch run queued or in progress; last batch (42438344654) already recorded in 2169b7e.
- **Decision:** took top `ready` backlog item B9 and, as the backlog allows, B10 in the same run -> E012, val only, 2 trials, each with the E009 follow-up rule (mean > 1.0 pip, CI lower > 0, binom p < 0.05). Experiment ID E012 reassigned from blocked B6 (which had no registry row).
- **Fixed before data:** a SIGNAL counts as a LEAD only if mean net at SPEC 4 costs (bid/ask + 0.1 slippage + 0.1 commission) and at costs x1.5 are both > 0 on val. Reason: E009 pooled ny_18 up-share 0.595 on all weekdays suggests a possible post-roll spread-normalisation artifact in mid quotes. E009 CANDIDATE (its pre-registered dev rule) is taken as lead criterion 1.
- **Next:** wait for the research-batch run, then Collect.

### 2026-11-08 R015 (unattended)
- **State:** research-batch run 42446726453 completed; outputs (82c6ccd) not yet recorded -> Collect step.
- **Decision:** dev reproduction matched E009 (n 312/313, +1.333/+1.240), so results are valid. Applied E012 rule exactly -> WEAK overall (Wed WEAK: +0.65 pips, CI includes 0, p 0.049; Thu NONE: +0.94 pips, p 0.14). Cost gate fails for both. Hypothesis rejected for these cells; no lead; no notification.
- **Next:** no `ready` backlog items (B6 blocked, B7/B8 parked) -> next run does a refill pass (step 4).

### 2026-11-08 R016 (unattended)
- **State:** no research-batch run queued or in progress; last batch (42446726453) already recorded in ed4dc35. No `ready` backlog items (B6 blocked, B7/B8 parked) -> Refill step (protocol step 4).
- **Pass:** literature on event-driven USD moves, following the E012 lesson (target liquid hours or event mechanisms). Verified: Mueller, Tahbaz-Salehi & Vedolin (2017, JF); Karnaukh (2018 WP); Almeida, Goodhart & Payne (1998, JFQA). Robot Wealth NFP-drift note logged as external (look-ahead, not testable).
- **Added:** B11 (FOMC statement-day long EUR/USD, dev, 1 trial) and B12 (NFP 15-min reaction continuation, dev, 1 trial), both with draft rules fixed now, before any data.
- **Not added:** Karnaukh's signalled-meeting drift (needs fed funds futures, no source); pre-NFP drift (look-ahead).
- **Blocker noted:** federalreserve.gov could not be opened from this workspace (fetch permission timeout). Event dates must come from official pages, fetched on the runner if needed; no dates typed from memory.
- **Next:** top `ready` item is B11; its first step is building and checking the FOMC date file.

### 2026-11-08 R017 (unattended)
- **State:** no research-batch run queued or in progress; last batch (42446726453) recorded in ed4dc35. Top `ready` backlog item: B11.
- **Decision:** pre-registered B11 as E013 (dev only, 1 trial; rule: mean > 10 pips AND block-bootstrap CI lower > 0 AND one-sided
  t p < 0.05). Bootstrap block fixed at 4 meetings before any data (meetings ~6 weeks apart).
- **Data route:** federalreserve.gov still blocked from this workspace (proxy 403), so B11 option (a): the runner fetches and parses
  the official pages and commits `backtests/calendars/` for review **before** the test runs. This batch does no experiment.
- **Next:** after the run, review the fetch report (8 scheduled meetings per year 2015-2023, source URLs, unscheduled actions listed).
  If valid, copy to `data/calendars/fomc_dates.csv` and queue phase 2 (`scripts/run_e013_fomc_day.py`). If not, fix the parser from
  the committed raw HTML and re-fetch (pipeline fix, not a new trial).

### 2026-11-08 R018 (unattended)
- **State:** research-batch run 42458841737 (E013 phase 1, FOMC date fetch) finished `success`; outputs in bec9c7b. No run queued.
- **Review of `backtests/calendars/fomc_fetch_report.json`:** `all_years_valid: false`. 2015, 2016, 2020 valid (historical pages);
  2021-2023 valid (fomccalendars.htm; historical pages 404). **2017 (6), 2018 (7), 2019 (7 scheduled) invalid.** Cause, from the
  committed raw HTML: the historical pages write cross-month meetings as `Jan/Feb 31-1 Meeting - 2017`, `Oct/Nov 31-1`,
  `Jul/Aug 31-1`, `April/May 30-1`; `parse_heading` only handled `April 30-May 1`. A second issue: 2020's
  `March 17-18 (cancelled) Meeting` was parsed as a normal scheduled meeting, but no statement was issued that day.
- **Decision (pipeline fix, no new trial, no price data seen):** fix the parser (slash cross-month headings) and add a `cancelled`
  flag. Cancelled slots still count toward the 8-per-year check (they were scheduled) but are excluded from the E013 test and listed,
  in the same way as unscheduled actions. This applies the methodology's intent (a statement day needs a statement); the window,
  rule, thresholds and block are unchanged. Tests added against the committed 2017-2019 raw pages (all now parse to 8).
- **Next:** re-queue phase 1 (re-fetch with the fixed parser). The following run reviews the new report; if every year is valid it
  promotes the CSV to `data/calendars/fomc_dates.csv` and queues phase 2. Pipeline failures so far on this line: 1 (parse).

### 2026-11-08 R019 (unattended)
- **State:** research-batch run 42462817989 (E013 phase 1 re-fetch) finished `success`; outputs in 952a8a1. No run queued.
- **Review of `backtests/calendars/fomc_fetch_report.json`:** `all_years_valid: true`; 8 scheduled meetings each year 2015-2023 (72);
  statement dates all weekdays; cross-month meetings correct (2017-02-01, 2017-11-01, 2018-08-01, 2019-05-01, 2023-02-01, 2023-11-01);
  unscheduled 2019-10-04, 2020-03-02, 2020-03-15 and cancelled 2020-03-18 flagged for exclusion. Source URL on every row.
- **Decision:** promote the file unchanged to `data/calendars/fomc_dates.csv` (test pins it to the runner output and the
  8-per-year / weekday / 47-dev-days checks) and queue E013 phase 2 exactly as pre-registered (dev only, 1 trial). No rule change.
- **Next:** record E013 results from `backtests/validation_reports/E013_results.json` with `fomc.decide_b11`.

### 2026-11-08 R020 (unattended)
- **State:** research-batch run 42467005834 (E013 phase 2, dev test) finished `success`; outputs in 48d4d0e, not yet recorded. No run queued.
  Protocol step 1 (collect). pytest 81 passed before recording.
- **Decision (rule applied exactly, `fomc.decide_b11`):** n 47, mean +21.284 pips > 10, block-4 CI (2.747, 38.163) lower > 0, one-sided t p 0.029 < 0.05 -> **SIGNAL** on dev.
  Cost gate passes on dev (SPEC 4 +20.81, x1.5 +20.57) but a LEAD needs a pre-registered val confirmation, so **no lead and no notification**.
- **Re-rank:** B11v (val confirmation, fixed by the E013 methodology before the run) is placed above B12. Reason: it is the only line
  that can produce a lead, its rule and window are already fixed, and the date file is validated, so it needs no new data work.
  B12 stays `ready` behind it.
- **Next run:** pre-register E014 = B11v (val only, 1 trial) with hypothesis/methodology/record.json/registry row before running; no OOS.

### 2026-11-08 R021 (unattended)
- **State:** latest research-batch run 42467005834 (E013 phase 2) already recorded in R020 (94dfc47). No run queued or in progress.
  Protocol step 3 (next experiment). pytest passed before any change.
- **Open questions:** B11v (val confirmation of E013 SIGNAL; `ready`, top), B12 NFP continuation (`ready`), B6 blocked (calendar), B7/B8 parked.
- **Decision:** pre-register and queue **E014 = B11v**, val only, 1 trial. Reason: it is the only open line that can produce a lead;
  window, rule, thresholds, bootstrap block and date file are fixed by E013 and unchanged. Expected val set: 20 scheduled statement days
  (2021-01-27..2023-06-14; test pins this). Script truncates bars to 2021-01-01..2023-06-30 so OOS is never read.
- **Next run:** record E014 from `backtests/validation_reports/E014_results.json` with `fomc.decide_b11` and the LEAD cost gate.

### 2026-11-08 R022 (unattended)
- **State:** research-batch run 42475560383 (E014, queued in R021) completed success; outputs committed by github-actions[bot] in 671906f, not yet recorded.
  Protocol step 1 (collect). pytest passed (82) before any change.
- **Decision (rule applied exactly, `fomc.decide_b11`):** n 20, mean +19.99 > 10 but block-4 CI (-9.53, 51.02) lower <= 0 and one-sided t p 0.115 >= 0.05
  -> neither SIGNAL nor WEAK -> **NONE**. LEAD criterion 2 fails; no notification, no LEADS.md.
- **Consequence:** B11 line closed (rejected_hypotheses: not confirmed on val). OOS is not touched and not requested.
- **Next run:** top `ready` item is B12 (NFP 15-min reaction continuation, dev, 1 trial); needs the BLS release-date file fetched on the runner first.

### 2026-11-08 R023 (unattended)
- **State:** latest research-batch run 42475560383 (E014) already recorded in R022 (75ba047). No run queued or in progress.
  Protocol step 3 (next experiment). pytest passed before any change.
- **Open questions:** B12 NFP continuation (`ready`, top), B6 blocked (calendar), B7/B8 parked. No other `ready` items.
- **Decision:** pre-register **E015 = B12**, dev only, 1 trial. Reason: only `ready` item; monthly events answer the E014 lesson
  (~72 dev / ~29 val releases, so a dev SIGNAL can be confirmed on val); 08:45-09:45 NY is a liquid hour; builds the first piece of B6's calendar.
- **Phase 1 queued:** `scripts/fetch_nfp_dates.py` on the runner (bls.gov unreachable here: proxy 403). Source: BLS archive index
  `empsit.htm`; dates parsed from `empsit_MMDDYYYY.htm` links, never typed. Rule, windows and thresholds fixed in the E015 methodology now.
- **Risk:** BLS may refuse automated requests (403) from the runner too; the report records the HTTP status and the next run diagnoses.
- **Next run:** review `backtests/calendars/nfp_fetch_report.json` (12/yr, one per month, weekdays); promote and queue phase 2, or fix and re-fetch.

### 2026-11-08 R024 (unattended)
- **State:** research-batch run 42484931936 (E015 phase 1, BLS NFP date fetch) completed `success`; outputs in b8abbd6 (github-actions[bot]),
  not yet reviewed. No run queued or in progress. Protocol step 1 (collect). pytest passed (93) before any change.
- **Review of `backtests/calendars/nfp_fetch_report.json`:** HTTP 403, body "Access Denied"; 0 links parsed; `all_years_valid: false`.
  The date file is empty, so phase 2 cannot run.
- **Decision:** the 403 is the source refusing automated access, not a parser fault. A fix that tried alternative user agents / HTTP
  clients until one got through was drafted and then **dropped**: it would be bot-check circumvention. No workaround via mirrors or
  web caches either. E015 stays `preregistered` (0 trials); B12 set to `blocked`. Rule, windows, thresholds unchanged.
- **Needs human (not urgent, not a lead):** a sanctioned NFP release-date source, e.g. add a `FRED_API_KEY` Actions secret (FRED API
  release dates for the Employment Situation) or commit an official BLS schedule file by hand-download. Changing the source requires
  a dated data-rule note in backlog B12 before the re-fetch.
- **Pipeline:** the research-batch workflow itself is healthy (5/5 recent runs success); this is a single-source data block, so no
  "pipeline blocked" notification. Next run: no `ready` items remain (B6/B12 blocked, B7/B8 parked) -> refill pass (step 4).

### 2026-11-08 R025 (unattended)
- **State:** latest research-batch run 42484931936 (E015 phase 1) already recorded in R024 (042cd44). No run queued or in progress.
  No `ready` backlog items (B6/B12 blocked, B7/B8 parked) -> Refill step (protocol step 4). pytest passed (93) before any change.
- **Pass:** this workspace could not open any page this run (fetch permission timeout on nd.edu, cmegroup.com, snb.ch, doi.org). No new
  citation is added to research/. Both new items rest on entries already VERIFIED (abstract) on 2026-11-07 (Baltussen et al. 2021;
  Breedon & Ranaldo 2013); the one new factual input (CME Euro FX settlement time) is marked UNVERIFIED and must be fetched on the runner.
- **Added:** B13 (intraday momentum into the CME FX futures settlement, dev, 1 trial; phase 1 = official settlement time on runner) and
  B14 (home-hours depreciation: short 03:00-08:00 NY, long 12:00-17:00 NY, val only, 1 trial). Windows and draft rules fixed now, before data.
- **Ranking:** B13 above B14. B13 has a recent multi-asset publication incl. currencies, a liquid US-afternoon window, and leaves val clean
  for confirmation; B14 can only use val (dev scanned in E009), so it cannot reach LEAD status without an OOS decision, and E001 lowers its prior.
- **Not added:** a 17:00 NY roll-anchored intraday-momentum variant (roll-hour spreads 1.5+ pips, E012 lesson).
- **Next run:** pre-register B13 (E016); phase 1 fetches the CME settlement procedure page on the runner; a 403 blocks the item (no circumvention).

### 2026-11-08 R026 (unattended)
- **State:** latest research-batch run 42484931936 already recorded (R024). No run queued or in progress. pytest passed (93) before
  any change. Top `ready` item: B13 (intraday momentum into the CME FX futures settlement) -> protocol step 3, pre-register as E016.
- **Why B13 (unchanged from R025 ranking):** published multi-asset mechanism incl. currencies, liquid US-afternoon window, keeps val
  clean for confirmation; B14 can only use val.
- **Source check before pre-registering (R024 lesson):** a web-fetch from this workspace opened
  https://www.cmegroup.com/market-data/files/Daily-Settlement-Time-Ranges.pdf (HTTP 200): one FX row, "FX: 13:59:30-14:00:00 CT"
  (undated, not split by product). The two Client Systems Wiki pages redirect to cmegroupclientsite.atlassian.net and could not be
  read here. So CME permits automated access to at least one official source. The value is NOT used yet: phase 1 fetches the pages
  on the runner and saves them; the next run reviews and promotes S. https://www.cmegroup.com/notices/ser/2020/09/SER-8591.pdf was
  also opened: it moved equity-index settlement (3:15 -> 3:00 pm CT, Oct 2020) and says nothing about FX.
- **Fixed before data:** window r1 = roll -> S-30, r2 = S-30 -> S (CT), 1-pip no-trade band, B1 rule, block-20 bootstrap, dev only,
  1 trial. Holidays/early closes not excluded (no exchange calendar). Dropped the backlog's descriptive next-day reversal reading.
- **Risk:** the PDF is undated; if no source shows S over 2015-2020, the review records the "unchanged S" assumption as a risk.
- **Next run:** review the phase-1 report; promote and queue phase 2, or block (no circumvention of a refusal).

### 2026-11-08 R027 (unattended)
- **State:** research-batch run 42500439921 (E016 phase 1) completed; outputs committed by github-actions[bot] (4942183) and not yet
  reviewed -> protocol step 1 (collect). pytest passed (102) before any change.
- **Review:** all three official CME URLs returned `TimeoutError` after 60 s (http_status -1, no body). Not a refusal, not valid;
  nothing promoted, no price data touched, 0 trials used.
- **Decision:** diagnose as a transport timeout and re-queue phase 1 once, with a 120 s timeout and up to 3 attempts on transport
  errors only (refusals final), same honest User-Agent and URLs. A stop rule was written into the E016 methodology before the
  re-fetch: a second failure blocks B13 (silent timeouts treated as refusal; no further workaround).
- **Why not fetch in-session instead:** the E016 methodology fixes the runner copy as the record; changing that after a failed run
  would be a protocol change, not a fix.
- **Next run:** review the re-fetch report; promote S and queue phase 2, or block B13 and move to B14.

### 2026-11-08 R028 (unattended)
- **State:** research-batch run 42504753112 (E016 phase-1 re-fetch) completed; outputs committed by github-actions[bot] (f543bec)
  and not yet reviewed -> protocol step 1 (collect). pytest passed (103) before any change.
- **Review:** all three CME URLs timed out on all 3 attempts (120 s each); `valid: false`, no settlement window.
- **Decision:** apply the R027 stop rule exactly: E016/B13 `blocked`, 0 trials, no further fetch attempts. Not a pipeline failure
  (the workflow itself succeeded), so no human notification; B12 and B13 both await a human source decision.
- **Next run:** top `ready` item is B14 (home-hours depreciation, val only, 1 trial, data in repo).

### 2026-11-08 R029 (unattended)
- **State:** last research-batch run 42504753112 already recorded (R028); no run queued or in progress -> protocol step 3 (next experiment).
  pytest passed (103) before any change.
- **Pick:** B14 (home-hours depreciation, val only, 1 trial) is the top `ready` item; B6/B12/B13 blocked, B7/B8 parked.
- **Source check:** tried the SNB working paper 2012-04 page, its PDF and the DOI page via web-fetch; all failed (fetch-permission
  timeout, nothing read). Paper hour definitions stay UNVERIFIED; the R025 windows (03:00-08:00 and 12:00-17:00 NY) are used unchanged.
- **Fixed before data:** both legs required per date (>= 275/300 bars each), B1 rule, block-20 bootstrap, val only; SPEC 4 costs per leg
  (2 round trips/day); max-spread rule reported, not applied. A val SIGNAL surviving x1.5 is a human-OOS candidate, not a LEAD.
- **Next run:** collect E017 results from the research-batch run.

### 2026-11-08 R030 (unattended)
- **State:** research-batch run 42515271388 (E017) finished successfully; outputs committed in 86f67f5 and not yet recorded -> protocol step 1 (collect).
  pytest passed (112).
- **Decision:** pre-registered B1 rule applied exactly: mean +2.179 > 1 and CI lower 0.001 > 0, but binomial p 0.451 -> **WEAK**.
  Cost gate fails (SPEC 4 -0.382, x1.5 -1.663). Not a human-OOS candidate, not a LEAD; no notification.
- **Next run:** no `ready` backlog items (B6/B12/B13 blocked, B7/B8 parked) -> refill pass, preferring inputs already in the repo.

### 2026-11-08 R031 (unattended)
- **State:** last research-batch run 42515271388 (E017) already recorded (R030, 5df2345); no run queued or in progress. No `ready`
  backlog items (B6/B12/B13 blocked, B7/B8 parked) -> protocol step 4 (refill). pytest passed (112) before any change.
- **Literature pass:** opened (HTTP 200) the RePEc record for Moskowitz, Ooi & Pedersen (2012, JFE) and the FRBNY Staff Report 150 page
  plus RePEc record for Osler (2002, price cascades). Osler's 2005 journal venue was not on the pages: marked UNVERIFIED.
- **Selection criteria (R028/R030 lessons):** inputs already in the repo (price data only, no external source); not a time-of-day
  window (dev was scanned by E009); no entries/exits between 16:30 and 18:30 NY.
- **Added:** B15 round-number crossing continuation (dev, 1 trial, B1 rule) and B16 12-month time-series momentum with 16:00-16:00 NY
  daily hold (dev, 1 trial, mean/CI/t rule). Ranked B15 above B16: higher power (~2,000 events vs ~1,250 overlapping days) and a
  microstructure mechanism closer to the project's intraday focus. 0 trials used.
- **Next run:** pre-register B15 as E018.

### 2026-11-08 R032 (unattended)
- **State:** last research-batch run 42515271388 (E017) already recorded (R030); no run queued or in progress -> protocol step 3.
  pytest passed (112) before any change.
- **Pick:** B15 (round-number crossing continuation, dev, 1 trial) is the top `ready` item; B6/B12/B13 blocked, B7/B8 parked; B16 next.
- **Fixed before data (beyond the backlog draft, all mechanical):** crossing price = mid close held as integer (exact levels);
  down-crossing = mid(t-1) > L >= mid(t) (mirror of the up rule); crossings across the 17:00 NY roll ignored; multi-level bars use the
  level nearest the close; "first crossing" counts either direction; entry/exit fill within 5 min; skip reasons counted in a fixed order.
  Bars outside dev are dropped before computing. Decision rule unchanged from the backlog draft.
- **Next run:** collect E018 results from the research-batch run.

### 2026-11-08 R033 (unattended)
- **State:** research-batch run 42530297453 (E018) finished successfully; outputs committed in 2c6178c and not yet recorded -> protocol step 1 (collect).
  pytest passed (124).
- **Decision:** pre-registered B1 rule applied exactly: mean -0.128 (not > 0), CI (-0.989, 0.714), binomial p 0.280 -> **NONE**.
  Cost check negative (SPEC 4 -0.628, x1.5 -0.879). Not a LEAD; no notification. Control-level reversal noted as descriptive only.
- **Next run:** B16 (12-month TSMOM, daily hold, dev) is the top `ready` item.

### 2026-11-09 R034 (unattended)
- **State:** last research-batch run 42530297453 (E018) already recorded (R033); no run queued or in progress -> protocol step 3.
  pytest passed (124) before any change.
- **Pick:** B16 (12-month time-series momentum, daily 16:00 NY hold, dev, 1 trial) is the top `ready` item; B6/B12/B13 blocked,
  B7/B8 parked.
- **Fixed before data (beyond the backlog draft, all mechanical):** trading-date list = unique `sessions.trading_date` of dev bars;
  16:00 NY quote = open of first bar in [16:00, 16:05) NY; s = 0 days kept as flat (signed 0); exclusion order missing_now ->
  missing_past -> missing_next, last date no_next; round trips = runs of the same non-zero signal on consecutive dates, costs charged
  per round trip. Bars outside dev are dropped before computing, so lookback and hold never leave dev. Decision rule unchanged.
- **Next run:** collect E019 results from the research-batch run.

### 2026-11-09 R035 (unattended)
- **State:** research-batch run 42540081769 (E019) finished successfully; outputs committed in 99da3aa and not yet recorded -> protocol step 1 (collect).
  pytest passed (133).
- **Decision:** pre-registered `tsmom.decide_b16` rule applied exactly: mean -0.644 pips/day (not > 0), CI (-3.196, 1.978), t p 0.678 -> **NONE**.
  Cost check negative (SPEC 4 -0.674, x1.5 -0.689 per day). Not a LEAD; no notification.
- **Next run:** no `ready` backlog items -> refill (literature/evidence pass, verified links only).

### 2026-11-09 R036 (unattended)
- **State:** last research-batch run 42540081769 (E019) already recorded (R035, 31cb2f8); no run queued or in progress. No `ready`
  backlog items (B6/B12/B13 blocked, B7/B8 parked) -> protocol step 4 (refill). pytest passed (133) before any change.
- **Literature pass:** opened the RePEc, Southampton and NTU records for Dao, McGroarty & Urquhart (2016, JMFM, weekend overreaction in
  spot FX) and the RePEc and Montclair records for Rentzler, Tandon & Yu (2006, JFM, intraday reversals in currency futures). Thresholds
  and horizons of both papers are not in the abstracts: marked UNVERIFIED; all B17/B18 parameters fixed here before any data.
  Bush & Stephens (2016, JBEF, Monday effect in EUR/USD) opened but its abstract has no testable definition: not used.
  centaur.reading.ac.uk returned a bot-protection page: not circumvented.
- **Selection criteria (R028/R030/R035 lessons):** repo price data only; conditional, not an unconditional time-of-day window; no fixed
  timestamp between 16:30 and 18:30 NY; event-based tests with a power note stating the mean needed to clear the CI.
- **Added:** B17 weekend-gap reversal (dev, 1 trial) and B18 next-session reversal after a large daily move (dev, 1 trial), both with a
  rolling past-only percentile threshold. Ranked B17 above B18: spot-FX source with a reported out-of-sample result vs 1988-2003 futures.
  0 trials used (dev 229, total 233).
- **Next run:** pre-register B17 as E020.

### 2026-11-09 R037 (unattended)
- **State:** last research-batch run 42540081769 (E019) recorded in R035; no run queued or in progress. Top `ready` backlog item is
  B17 (weekend-gap reversal) -> protocol step 3. pytest passed (133) before any change.
- **Choice:** B17 ranked above B18 in R036 (spot-FX source with a reported out-of-sample result). Pre-registered as E020 with the
  backlog draft unchanged; implementation choices fixed now, before data: weekends indexed by calendar Monday, numpy linear
  percentile, spread-skipped events kept in the |G| history, missing-bar exclusion order F, M, X.
- **Next run:** collect the research-batch outputs for E020 and apply `decide_b17`.

### 2026-11-09 R038 (unattended)
- **State:** research-batch run 42556248995 (E020) finished successfully; outputs committed in 7e24c07 and not yet recorded -> protocol step 1 (collect).
  pytest passed (143).
- **Decision:** pre-registered `weekend_gap.decide_b17` rule applied exactly: mean -1.574 pips (not > 0), CI (-12.699, 7.03), t p 0.6267 -> **NONE**.
  Cost check negative (SPEC 4 -2.108, x1.5 -2.374 per event). Not a LEAD; no notification. The descriptive gap-extension reading is
  post-hoc; not added to the backlog as a dev re-test.
- **Next run:** pre-register B18 (next-session reversal after a large daily move, dev) as E021.

### 2026-11-09 R039 (unattended)
- **State:** last research-batch run 42556248995 (E020) recorded in R038; no run queued or in progress. Top (only) `ready` backlog
  item is B18 (next-session reversal after a large daily move) -> protocol step 3. pytest passed (143) before any change.
- **Choice:** B18 pre-registered as E021 with the backlog draft unchanged. Implementation choices fixed now, before data: quotes are
  bar opens in [hh:mm, hh:mm+5) NY; previous/next trading date = adjacent dates in the dev trading-date set; Fridays stay in the
  rolling |R| history but are not events; a large D whose next trading date is not D + 1 calendar day is excluded and counted;
  exclusion order friday, next_not_adjacent, missing_entry, missing_exit, spread. Descriptive control = same trade on non-large,
  non-Friday dates.
- **Next run:** collect the research-batch outputs for E021 and apply `decide_b18`.

### 2026-11-09 R040 (unattended)
- **State:** research-batch run 42567407426 (E021) finished successfully; outputs committed in 73ecba1 and not yet recorded -> protocol step 1 (collect).
  pytest passed (154).
- **Decision:** pre-registered `daily_reversal.decide_b18` rule applied exactly: mean -2.55 pips (not > 0), CI (-7.097, 4.167), t p 0.7756 -> **NONE**.
  Cost check negative (SPEC 4 -3.041, x1.5 -3.287 per event). Not a LEAD; no notification. The up/down asymmetry is post-hoc
  (dev downtrend) and is not added to the backlog as a dev re-test.
- **Next run:** no `ready` backlog items -> refill (literature pass, verified links only).

### 2026-11-09 R041 (unattended)
- **State:** last research-batch run 42567407426 (E021) recorded in R040; no run queued or in progress (latest 5 runs all completed
  success). No `ready` backlog items (B6, B12, B13 blocked; B7, B8 parked) -> protocol step 4 (refill). pytest passed (154).
- **Literature pass:** opened (HTTP 200) Krohn-Mueller-Whelan AEA 2019 "FX Premia Around the Clock" and AEA 2020 fixings draft,
  Evans MPRA 60171 (already listed as Evans 2018), Kostakis-McBride-Sarno-Wang CEAM project page, CXO summary of Breedon-Ranaldo
  (already listed), and a Stern 2018 SNB-event paper without title page (not used). Table values read only via model summary of
  truncated PDFs are marked UNVERIFIED in research/academic_studies.md.
- **Choice:** added B19 (short 02:00-08:15 NY on high-vol dates) and B20 (long 11:05-16:00 NY on high-vol dates), both dev, 1 trial
  each, one variable (vol-state conditioning) relative to tested unconditional relatives (E010/E007/E017). Ranked B19 first: its window
  avoids the 08:30 US releases and the FOMC 14:00 statement. Month-end hedge-rebalancing idea not added (practitioner sources only,
  needs equity data). Fix-pattern line has been weak across E007/E010/E011/E017, so prior expectation is low; a NONE closes the
  vol-state reading of this line.
- **Next run:** pre-register B19 as E022.

### 2026-11-09 R042 (unattended)
- **State:** last research-batch run 42567407426 (E021) recorded in R040; no run queued or in progress (latest 5 runs all completed
  success). Top `ready` backlog item is B19 (pre-ECB-fix short on high-vol dates) -> protocol step 3. pytest passed (154) before any
  change.
- **Choice:** B19 pre-registered as E022 with the backlog draft unchanged. Implementation choices fixed now, before data: range =
  full trading-date mid high-low from 1-minute bars; coverage >= 90% of 1,440 bars, invalid dates left out of the rolling history;
  P = adjacent date in the dev trading-date set; exclusion order missing_entry, missing_exit, spread; exit fixed at 08:15 NY (not
  shifted in DST-mismatch weeks). Descriptive control = same short on normal (non-high-vol) dates after burn-in.
- **Test note:** the random-walk check is a SIGNAL rate <= 0.10 over 40 seeds rather than "never SIGNAL" over 5 seeds (seed 0 gave a
  chance SIGNAL at alpha 0.05; 2/40 = 0.05 overall, as expected under the null).
- **Next run:** collect the research-batch outputs for E022 and apply `decide_b19`.

### 2026-11-09 R043 (unattended)
- **State:** research-batch run 42585915012 (E022) finished successfully; outputs committed in 6b6aba6 and not yet recorded -> protocol
  step 1 (collect). pytest passed (165).
- **Decision:** pre-registered `vol_state_fix.decide_b19` applied exactly: mean +3.646 pips (> 1.0), CI (0.011, 7.751) lower > 0,
  one-sided t p 0.0133 -> **SIGNAL on dev**. Cost check positive (SPEC 4 +3.139, x1.5 +2.886). Not a LEAD (no val confirmation yet);
  no notification.
- **Re-rank:** added B19v (val confirmation, identical rule, val only, 1 trial) and ranked it above B20. Reason: E022's methodology,
  written before data, specified "SIGNAL -> queue val confirmation B19v"; a confirmation step on an open SIGNAL is higher value than a
  new dev idea, and B20 does not depend on B19 (fixed in R041), so the order change does not alter B20's pre-registration.
- **Cautions logged (no new numbers):** marginal CI; normal-date control also positive, so the conditioning is not shown to matter;
  E017 already saw an unconditional related window on val.
- **Next run:** pre-register B19v as E023 (val only) and queue it.

### 2026-11-09 R044 (unattended)
- **State:** last research-batch run 42585915012 (E022) recorded in R043; no run queued or in progress (latest 5 runs all completed
  success). Top `ready` backlog item is B19v -> protocol step 3. pytest passed (165) before any change.
- **Choice:** B19v pre-registered as E023 (val only, 1 trial) with the E022 definitions and `decide_b19` rule unchanged; the only
  variable changed is the block. Implementation choices fixed now, before data: bars at or after 2023-07-01 UTC dropped first, then
  non-val trading dates (`vol_state_fix.restrict_to_block`); rolling history and 60-date burn-in built from val dates only (no dev
  history), so val is independent of dev. LEAD flag computed in the script from the pre-registered gate (SIGNAL and SPEC 4 and x1.5
  net > 0).
- **Expectation stated before data:** with ~190 val events the SE is ~2.2-2.6 pips; a val mean near dev's +3.6 would likely be WEAK.
- **Next run:** collect the research-batch outputs for E023 and apply `decide_b19`.

### 2026-11-09 R045 (unattended)
- **State:** research-batch run 42600685892 (E023) completed success; outputs committed by github-actions[bot] (4ab24c6) and not yet
  recorded -> protocol step 1 (collect). No run queued or in progress. pytest passed (166) before recording.
- **Decision:** `decide_b19` applied exactly to the val outputs: mean +1.197 > 1.0 but CI lower -3.144 and t p 0.304 -> NONE. LEAD
  condition 2 fails; no notification. B19 line closed per the pre-registered "what follows".
- **Next run:** B20 is the top `ready` item -> pre-register and queue it (dev only).

### 2026-11-09 R046 (unattended)
- **State:** last research-batch run 42600685892 (E023) recorded in R045; no run queued or in progress (latest 5 runs all completed
  success). Top (only) `ready` backlog item is B20 -> protocol step 3. pytest passed (166) before any change. Local clone's stale
  `main` (old pre-rewrite hashes) was reset to origin/main; the old ref kept as local branch `stale-local-main`, nothing pushed.
- **Choice:** B20 pre-registered as E024 (dev only, 1 trial), all parameters as fixed in R041: E022's vol-state definition, long
  11:05 -> 16:00 NY, entry spread skip 2.0 pips, `decide_b20` = E022 rule. Implementation: `vol_state_fix.build_days` /
  `frame_from_bars` got optional `side` and window arguments whose defaults keep E022/E023 behaviour (tested). FOMC statement days
  (scheduled, non-cancelled) reported descriptively, not in the rule.
- **Context stated before data:** same condition failed val in E023; prior expectation low. SE ~1.1-1.3 pips.
- **Next run:** collect the research-batch outputs for E024 and apply `decide_b20`.

### 2026-11-09 R047 (unattended)
- **State:** research-batch run 42617055931 (E024) finished successfully; outputs committed in a1bfd0d by github-actions[bot] and not yet
  recorded -> protocol step 1 (collect). No run queued or in progress. pytest passed (173) before recording. Local stale `main` (diverged,
  pre-rewrite hashes) reset to origin/main again; nothing pushed from it.
- **Decision:** pre-registered `vol_state_london.decide_b20` applied exactly: mean +2.983 pips (> 1.0), CI (0.566, 4.847) lower > 0,
  one-sided t p 0.0053 -> **SIGNAL on dev**. Cost check positive (SPEC 4 +2.515, x1.5 +2.281). Not a LEAD (no val confirmation yet);
  no notification.
- **Backlog:** added B20v (val confirmation, identical rule, val only, 1 trial) as the only `ready` item, as fixed in E024's methodology
  before data ("SIGNAL -> queue val confirmation B20v").
- **Cautions logged (no new numbers):** all-dates result also positive, normal-date control CI includes 0, so the conditioning is not
  shown to matter; 2018-2019 negative; E017 saw an unconditional related window on val.
- **Next run:** pre-register B20v as E025 (val only) and queue it.

### 2026-11-09 R048 (unattended)
- **State:** last research-batch run 42617055931 (E024) completed and already recorded (a1522b7); no run queued or in progress ->
  protocol step 3 (next experiment). pytest passed (173) before changes; local detached checkout reset to origin/main.
- **Choice:** B20v is the only `ready` backlog item (fixed in E024's methodology before data). Pre-registered as E025: E024's rule and
  definitions unchanged, val block only, handled exactly as E023 (bars >= 2023-07-01 UTC dropped first, val-only burn-in), 1 val trial.
- **Prior stated before data:** low-to-moderate (sibling E022 failed val; E024 conditioning not shown to beat unconditional drift;
  SE ~1.8 pips on val so WEAK is plausible even if the effect is real). Rule not loosened.
- **Next run:** collect E025 outputs and apply `decide_b20` + lead cost gate.

### 2026-11-09 R049 (unattended)
- **State:** research-batch run 42634668404 (E025) completed success; outputs committed by github-actions[bot] (3b9cb59) and not yet
  recorded -> protocol step 1 (collect). No run queued or in progress. pytest passed (174) before recording; local checkout reset to origin/main.
- **Decision:** `decide_b20` applied exactly to the val outputs: mean +0.582 < 1.0, CI lower -1.992, t p 0.369 -> NONE. LEAD
  condition 2 fails (and cost gate fails at x1.5, -0.197); no notification. B20 line closed per the pre-registered "what follows".
- **Next run:** no `ready` backlog item remains -> refill pass (protocol step 4).

### 2026-11-09 R050 (unattended)
- **State:** last research-batch run 42634668404 (E025) completed and already recorded (164ddd5); no run queued or in progress; no
  `ready` backlog item (B6, B12, B13 blocked; B7, B8 parked) -> protocol step 4 (refill). Local stale `main` reset to origin/main
  (backup branch kept locally, nothing pushed from it).
- **Choice:** two price-data-only items not yet covered by any experiment. B21 gives a calendar-free route to the release-reaction
  question that B12 could not test (no sanctioned date source). B22 tests the intraday-momentum mechanism already in the literature file
  (Elaut et al. 2018) with a London-session analogue, without the CME settlement time that blocked B13. Order: B21 first (stronger
  mechanism evidence: two order-flow papers; B22 is a loose analogue, prior low after E001/E007 NONE).
- **Sources opened this run:** Evans & Lyons (2008) and Love & Payne (2008) RePEc abstract pages; DOIs not shown there (UNVERIFIED).
- **Next run:** pre-register B21 as E026 (dev only, 1 trial) and queue it.

### 2026-11-09 R051 (unattended)
- **State:** last research-batch run 42634668404 (E025) completed and already recorded; no run queued or in progress -> protocol
  step 3 (next experiment). Top `ready` item: B21 (ranked above B22 in R050).
- **Choice:** pre-register B21 as E026 (dev only, 1 trial) with every parameter and the decision rule exactly as drafted in the backlog
  (R050); no change after seeing any data (no conditional 08:30-08:45 return has been computed on dev).
- **Next run:** collect the E026 batch outputs and apply the rule; SIGNAL -> B21v (val), else B22.

### 2026-11-09 R052 (unattended)
- **State:** research-batch run 42664624217 (E026) completed success; outputs committed by github-actions[bot] (067d5aa) and not yet
  recorded -> protocol step 1 (collect). No run queued or in progress. pytest passed (183) before recording; local checkout reset to origin/main.
- **Decision:** `decide_b21` applied exactly to the dev outputs: mean -0.42 (not > 0), CI lower -5.278, t p 0.564 -> NONE. LEAD
  condition 1 fails (costs negative too); no notification. B21 line closed per the pre-registered "what follows".
- **Next run:** pre-register B22 (top `ready` item) as E027.

### 2026-11-09 R053 (unattended)
- **State:** last research-batch run 42664624217 (E026) completed and already recorded (R052); no run queued or in progress ->
  protocol step 3 (next experiment). Top `ready` item: B22 (only `ready` item). pytest passed (183) before any change. Local `main`
  had diverged from origin (stale pre-rewrite history); work done on a fresh branch from origin/main and pushed to main.
- **Choice:** pre-register B22 as E027 (dev only, 1 trial) with every parameter and the decision rule exactly as drafted in the backlog
  (R050), including the block-20 bootstrap; no change after seeing any data (no conditional 15:25-15:55 London return computed on dev).
- **Next run:** collect the E027 batch outputs and apply `decide_b22`; SIGNAL -> B22v (val), else backlog refill.

### 2026-11-09 R054 (unattended)
- **State:** research-batch run 42683469479 (E027) completed success; outputs committed by github-actions[bot] (405319c) and not yet
  recorded -> protocol step 1 (collect). No run queued or in progress. pytest passed (192) before recording; local checkout reset to origin/main.
- **Decision:** `decide_b22` applied exactly to the dev outputs: mean -0.008 (not > 0), CI lower -0.553, t p 0.511 -> NONE. LEAD
  condition 1 fails (costs negative too); no notification. B22 line closed per the pre-registered "what follows".
- **Next run:** no `ready` backlog item -> refill (literature pass, verified links only).

### 2026-11-09 R055 (unattended)
- **State:** last research-batch run 42683469479 (E027) completed and already recorded (R054, cae557d); no run queued or in progress;
  no `ready` backlog item (B6, B12, B13 blocked; B7, B8 parked) -> protocol step 4 (refill). pytest passed (192). Local stale `main`
  reset to origin/main.
- **Choice:** following lesson R052 (prefer sources that state a tradable horizon in spot FX), added two items from Caporale & Plastun
  (2019, Brunel WP 19-09), which states EURUSD overreaction-day entry/exit hours. B23 (same-day continuation, dev) uses only
  information known at entry, unlike the paper's full-day trigger. B24 (next-morning fade) is val only because E021's dev descriptive
  already covered the 16:00 -> 20:00 NY reversal window. Order: B23 then B24.
- **Not added:** pre-ECB drift (Quantpedia blog; equities, not FX, needs an ECB date calendar); Wiśniewska 2014 (no horizon or
  numbers); Rif & Utz 2021 (stocks, 1-minute).
- **Sources opened this run:** Brunel WP 19-09 PDF (partial verbatim), CEEOL record, RePEc QREF record, Quantpedia post. Data-clock
  time zone of the paper UNVERIFIED; NY mapping is our assumption, fixed before any data.
- **Next run:** pre-register B23 as E028 (dev only, 1 trial) and queue it.

### 2026-11-09 R056 (unattended)
- **State:** last research-batch run 42683469479 (E027) completed and already recorded (R054); no run queued or in progress ->
  protocol step 3 (next experiment). Top `ready` item: B23. pytest passed (192) before any change. Local stale `main` reset to
  origin/main (old history kept on local branch `stale-local-main`, not pushed).
- **Choice:** pre-register B23 as E028 (dev only, 1 trial) with every parameter and the decision rule exactly as drafted in the backlog
  (R055), including the block-5 bootstrap. Implementation details fixed now, before data: SD is the sample SD (ddof=1); the open quote
  is the first bar in [17:00, 17:05) NY assigned to trading date D; fewer than 10 events -> insufficient sample -> NONE.
  No conditional 12:00-16:30 NY return has been computed on dev.
- **Next run:** collect the E028 batch outputs and apply `decide_b23`; SIGNAL -> B23v (val), else B24.

### 2026-11-09 R057 (unattended)
- **State:** research-batch run 42712247364 (E028) completed success; outputs committed by github-actions[bot] (612642d) and not yet
  recorded -> protocol step 1 (collect). No run queued or in progress. pytest passed (202) before recording; local stale `main`
  reset to origin/main (old history kept on local branch `old-local-main`, not pushed).
- **Decision:** `decide_b23` applied exactly to the dev outputs: mean +1.061 (> 1.0) but CI lower -5.625 and t p 0.390 -> neither
  SIGNAL nor WEAK -> NONE. LEAD condition 1 fails; no notification. B23 line closed per the pre-registered "what follows". The
  up-move/down-move split is post-hoc and is not queued.
- **Next run:** pre-register B24 (val only) and queue it.

### 2026-11-10 R058 (unattended)
- **State:** last research-batch run 42712247364 (E028) completed and already recorded (R057); no run queued or in progress ->
  protocol step 3 (next experiment). Top `ready` item: B24. pytest passed (202) before any change. Worked on a detached HEAD at
  origin/main (local stale `main` left untouched).
- **Choice:** pre-register B24 as E029 (val only, val-only burn-in, 1 trial) with every parameter and the decision rule exactly as
  drafted in the backlog (R055). Implementation details fixed now, before data: close quote = first bar in [16:55, 17:00) NY; entry =
  first bar in [17:05, 17:10) NY of the next trading date (N = D + 1 calendar day); valid Fridays stay in the rolling history, only
  their trade is excluded; exclusion order friday -> missing entry -> missing exit -> spread; SD ddof=1; fewer than 10 events ->
  insufficient sample -> NONE. Null calibration at val size (scratch, 300 seeds): SIGNAL rate 4.3%.
- **Why val is clean:** no val experiment has conditioned an overnight return on the previous day's move (E012/E017 unconditional,
  E023/E025 other windows on unsigned range).
- **Next run:** collect the E029 batch outputs and apply `decide_b24`. Any outcome: no LEAD possible from a val-only test; WEAK/NONE
  -> B24 closed and backlog refill; SIGNAL -> logged for a human decision.

### 2026-11-10 R059 (unattended)
- **State:** research-batch run 42728790080 (E029) completed successfully; outputs (commit cf4751a) not yet recorded -> protocol step 1
  (collect). pytest passed (213) before any change. Worked on a branch at origin/main (stale local `main` kept as
  `stale-local-main-backup`, untouched).
- **Decision applied exactly:** `decide_b24` -> NONE (insufficient sample, 4 tested events < 10). Thresholds, spread cap and entry time
  unchanged after seeing results (CLAUDE.md rule 7).
- **Why it failed:** 19 of 34 events were above the 2.0-pip spread cap at 17:05 NY. Logged as a lesson: check roll-hour entry spreads
  on dev before pre-registering.
- **Next run:** no `ready` backlog item -> refill (literature/evidence pass, 2-3 pre-registrable items). No LEAD, no notification.

### 2026-11-10 R060 (unattended)
- **State:** last research-batch run 42728790080 (E029) completed and already recorded (R059); no run queued or in progress; no
  `ready` backlog item -> protocol step 4 (refill). pytest passed (213) before any change. Worked on a branch at origin/main (stale
  local `main` left untouched).
- **Literature pass:** opened Ito & Yamada (JIE 2017 / NBER 22820 abstracts), Popović & Đurović (Applied Economics 2014 abstract),
  Zheng (2023 JMP introduction), Vasileiou (2024, JSE equity TOM; not relevant). NBER full-text PDF could not be fetched (permission
  not granted), so the gotobi definition is marked UNVERIFIED.
- **Choice:** added B25 (short EUR/USD 08:55 -> 09:55 Tokyo on gotobi dates, dev) and B26 (long 09:55 -> 10:55 Tokyo on gotobi
  dates, dev). Reason: the mechanism (predictable dollar-buying order flow into the Tokyo fix) exists in the spot FX market itself
  (lesson R054), E011 deliberately left the gotobi subset untested, n ~460 on dev gives a tight CI (lesson R057), and the entry is
  far from the 17:00 NY roll (lesson R059; E011 median entry spread 0.4). Popović-Đurović Friday 00-03 not added: E009 dev cells do
  not support it and the time zone is unknown.
- **Next run:** pre-register B25 as the next experiment.

### 2026-11-10 R061 (unattended)
- **State:** last research-batch run 42728790080 (E029) completed and already recorded (R059); no run queued or in progress ->
  protocol step 3 (next experiment). Top `ready` item: B25. pytest passed (213) before any change. Local `main` was a stale shallow
  history; moved to origin/main with `checkout -B` (old history kept on local branch `old-local-main`, not pushed).
- **Choice:** pre-register B25 as E030 (dev only, 1 trial), parent E011, with every parameter and the decision rule exactly as drafted
  in the backlog (R060). Implementation details fixed now, before data: universe = Mon-Fri trading dates (= Tokyo date for this
  window); E011's >= 55-of-60-bar coverage rule kept as an exclusion (`low_coverage`, counted, after missing quotes and before the
  spread cap); quotes are the first-bar open in [hh:mm, hh:mm+5) Tokyo as written in the backlog; fewer than 40 events (2 x block)
  -> insufficient sample -> NONE. `month_end` flag = a source day is the month's last day (descriptive only).
- **Next run:** collect the E030 batch outputs and apply `decide_b25`; SIGNAL -> B25v (val), else B26.

### 2026-11-10 R062 (unattended)
- **State:** research-batch run 42749648254 (E030) completed success; outputs committed by github-actions[bot] in 9e2c50a, not yet
  recorded -> protocol step 1 (collect). pytest passed (235) before recording. Local `main` was again a stale divergent history;
  reset to origin/main (old history kept on local branch `stale-local-main`, not pushed).
- **Decision:** applied `gotobi_fix.decide_b25` exactly: mean +0.180 < 1.0, CI (-0.552, 1.245) includes 0, t p 0.3224 -> NONE. No lead.
  Dev trial count 236 -> 237, total 243 -> 244.
- **Post-hoc note:** month-end gotobi subset (n 72, +2.639) is descriptive only; not queued (would be a dev re-test of a subset seen
  after the result, against CLAUDE.md rule 6/7 spirit). No backlog item added for it.
- **Next run:** B26 is the top `ready` item: pre-register as E031 (dev, 1 trial) with the backlog rule unchanged.

### 2026-11-10 R063 (unattended)
- **State:** last research-batch run 42749648254 (E030) completed and recorded in R062; no run queued or in progress -> protocol step 3
  (next experiment). Top `ready` item: B26. pytest passed (235) before any change. Local `main` was again stale/divergent; reset to
  origin/main (old history on local branch `stale-local-main`, not pushed).
- **Choice:** pre-register B26 as E031 (dev only, 1 trial), parent E011 (post-fix window), with every parameter and the decision rule
  exactly as drafted in the backlog (R060) and E030's implementation details reused unchanged (universe, quote rule, exclusion order,
  >= 55-of-60 coverage on the post-fix hour, spread cap at the 09:55 entry, block 20, < 40 events -> NONE). The 08:55 quote is used
  only for the descriptive pre-fix-sign split (exploratory, fixed now) and never excludes an event. Written before any data.
- **Next run:** collect the E031 batch outputs and apply `decide_b26`; SIGNAL -> B26v (val), else B26 closed and backlog refill.

### 2026-11-10 R064 (unattended)
- **State:** research-batch run 42762105863 (E031) completed success; outputs committed by github-actions[bot] in 74fae18, not yet
  recorded -> protocol step 1 (collect). pytest passed (243) before recording. Local clone was on a detached HEAD; reset to origin/main.
- **Decision:** applied `gotobi_postfix.decide_b26` exactly: mean +0.799 < 1.0 and CI (-0.154, 1.632) includes 0 -> not SIGNAL;
  mean > 0 and t p 0.0244 < 0.05 -> WEAK. No lead. Dev trial count 237 -> 238, total 244 -> 245.
- **Post-hoc note:** exploratory splits (after pre-fix down move +1.365, not weekend-shifted +1.160) are descriptive only and not
  queued; the control shows the same pattern, so they are not gotobi-specific.
- **Next run:** no `ready` backlog items -> refill (literature pass, 2-3 pre-registrable items).

### 2026-11-10 R065 (unattended)
- **State:** last research-batch run 42762105863 (E031) completed and recorded (R064); no run queued or in progress; no `ready`
  backlog item -> protocol step 4 (refill). pytest passed (243) before any change. Local clone was on a detached HEAD; reset to
  origin/main.
- **Literature pass (opened):** KMW Bank of Canada SWP 2021-48 (window definitions verbatim), Neuhierl & Weber 2017 (Booth page),
  Kumar 2015 and 2018 (abstracts), Ranaldo & Santucci de Magistris 2022 JFE (accepted PDF), Evans & Speight 2006 (Cardiff WP).
  Lucca & Moench (NY Fed SR512) could not be opened. Details in research/academic_studies.md.
- **Choice:** added one item, B27 (KMW post-Tokyo window, long EUR/USD 20:55 -> 02:00 NY, **val only**, 1 trial). Reason: published,
  unconditional, daily (n ~600 on val, lesson E014), entry away from the 17:00 roll (lesson R059), and the window's val returns have
  never been computed; dev is contaminated by E009's published hourly cells, so val is the only clean non-OOS block. Only one item
  was added (protocol asks for 2-3): FOMC-drift, turn-of-month, pre-Tokyo and pre-ECB candidates each failed a lesson or a
  contamination check (backlog refill note R065). Adding weaker items to reach a count would break CLAUDE.md rule 7 in spirit.
- **For the human (no action taken, not a lead):** the KMW unconditional pre-ECB window (short 02:00 -> 08:15 NY) is clean only on the
  locked OOS block. Dev E009 cells for 02:00-08:00 NY sum to about -3.2 pips (EUR down, the published sign); val all-date is
  contaminated by E023's descriptive output (~+1.2 pips signed). Testing it would need explicit OOS approval.
- **Next run:** pre-register B27 as the next experiment.

### 2026-11-10 R066 (unattended)
- **State:** last research-batch run 42762105863 (E031) completed and recorded (R064); no run queued or in progress; B27 is the top
  (only) `ready` item -> protocol step 3. pytest passed (243) before any change. Local main had diverged from origin (stale local
  history); kept as local branch `backup-old-local-main`, reset main to origin/main. Nothing pushed from the old history.
- **Choice:** pre-register B27 as E032 (val only, 1 trial), parameters and rule exactly as the backlog draft (R065): long EUR/USD
  20:55 -> 02:00 NY, E011 quote rule, >= 280/305 bars, 2.0-pip entry-spread cap, block-20 bootstrap, SIGNAL/WEAK/NONE thresholds as
  B25/B26, < 200 dates -> NONE. Val contamination check: no earlier val experiment computed this window's mean (E029 4 conditional
  events; E014 ~20 FOMC dates; E001/E006 Asian structure as predictors only); written in the hypothesis.
- **Outcome handling (fixed now):** val-only SIGNAL is not a LEAD; with SPEC 4 and x1.5 net > 0 it is logged here as an OOS candidate
  for the human, no notification. WEAK/NONE closes B27.
- **Next run:** collect E032 when the research-batch run finishes.

### 2026-11-10 R067 (unattended)
- **State:** research-batch run 42783232861 (E032) completed success; outputs committed by github-actions[bot] in a21f2cd, not yet
  recorded -> protocol step 1 (collect). pytest passed (252) before recording. Local main had diverged again (stale old history);
  renamed to local branch `stale-local-main-20261110`, checked out origin/main. Nothing pushed from the old history.
- **Decision:** applied `post_tokyo_kmw.decide_b27` exactly: n 636 >= 200; mean -0.534 not > 0 -> NONE (t p 0.830, CI (-1.606,
  0.669)). Not an OOS candidate, no lead. Val trial count 7 -> 8, total 245 -> 246.
- **Next run:** no `ready` backlog items -> refill (literature pass, 2-3 pre-registrable items). Tokyo-fix windows are closed.

### 2026-11-10 R068 (unattended)
- **State:** last research-batch run 42783232861 (E032) completed and recorded (R067, fb0d723); no run queued or in progress; no
  `ready` backlog item -> protocol step 4 (refill). pytest passed (252) before any change. Local clone was on a detached HEAD; reset
  main to origin/main.
- **Literature pass (opened):** Cespa-Gargano-Riddiough-Sarno "Foreign exchange volume" (JBS summary page; paper text not opened,
  journal details UNVERIFIED), Borisenko-Pozdeev 2017 WP (PDF), Stauskas-Sucarrat 2025 and Erdemlioglu-Laurent-Neely 2012 (not used).
  Details in research/academic_studies.md.
- **Choice:** added B28 (low-unexpected-volume next-day reversal) and B29 (high-unexpected-volume next-day continuation), dev, one shared
  experiment, 2 trials, p < 0.025 each. Reason: lesson R064 asks for new signals rather than date subsets of known WEAK effects; volume is
  a variable no experiment has used, the mechanism is published, the events are daily (n ~380 each on dev), and entry at 20:00 NY avoids
  the roll spread (lesson R059). B28 ranked first (the stronger published claim). Risks recorded in the items: Dukascopy volume is a proxy
  for CLS volume; high-UV days overlap E021 large-move days. A volume gate (missing/zero volume -> BLOCKED, 0 trials) is fixed now.
- **Not added:** central-bank pre-announcement drift (needs OIS expectations, too few events), same-time-of-day persistence (no FX
  source; E009 contamination), round-number reversals (redundant with E018). Backlog note R068.
- **Next run:** pre-register B28+B29 as the next experiment.

### 2026-11-10 R069 (unattended)
- **State:** last research-batch run 42783232861 (E032) completed and recorded (R067); no run queued or in progress; B28 and B29 are
  the top `ready` items -> protocol step 3. pytest passed (252) before any change. Local main was stale/diverged; reset to origin/main
  (nothing pushed from the old history).
- **Choice:** pre-register B28+B29 as E033 (dev only, one experiment, 2 trials, precedent E012), parameters and rule exactly as the
  backlog drafts (R068): UV = V / mean(previous 21 valid dates) - 1, rolling p33/p67 of 60 past UV values, R = 16:55 NY - 17:00 NY open,
  hold 20:00 NY D -> 16:55 NY D+1, Fridays excluded, 2.0-pip entry cap, block-10 bootstrap, p < 0.025 per arm, < 150 events -> NONE.
  Volume gate first (no column or > 1% zero/NaN dev bars -> BLOCKED, 0 trials).
- **Judgement calls fixed before data (written in the methodology):** a missing R quote is `missing_signal_quote` (not an event, listed
  first in the exclusion order); low-coverage dates never enter the volume history; percentile = numpy linear; the E021 overlap uses
  `daily_reversal.mark_events` on the same dev bars.
- **Outcome handling (fixed now):** SIGNAL in an arm -> its val confirmation (B28v/B29v) as a separate pre-registered experiment, not a
  LEAD yet; WEAK/NONE closes that arm; BLOCKED -> both items `blocked`, 0 trials.
- **Next run:** collect E033 when the research-batch run finishes.

### 2026-11-10 R070 (unattended)
- **State:** research-batch run 42808245508 (E033) completed, outputs committed by github-actions[bot] (b7585fc), not yet recorded ->
  protocol step 1 (collect). pytest passed (261).
- **Decision (rule applied exactly):** B28 NONE (mean -2.034, not > 0), B29 NONE (mean -0.213, not > 0). Both arms closed; no re-test.
  No lead. Trials: dev 240, val 8, total 248.
- **Next run:** no `ready` item remains -> backlog refill (lesson R070: prefer intraday windows or mechanisms with a stated effect size
  that clears the power bar).

### 2026-11-10 R071 (unattended)
- **State:** last research-batch run 42808245508 completed and recorded (R070); no run queued or in progress; no `ready` backlog item
  -> protocol step 4 (refill). pytest passed (261).
- **Evidence pass:** Melvin & Prins (2015) abstract opened on IDEAS (DOI 10.1016/j.finmar.2014.11.001); Marsh-Panagiotou-Payne (2017)
  WMR fix WP opened (first ~40% verbatim). Melvin-Prins slides and full text not openable: window, signal and EUR magnitude UNVERIFIED.
  Checked dukascopy-node 1.51.1 instrument list: `eusidxeur` (from 2014-06) and `usa500idxusd` exist, so the signal is buildable on the
  runner.
- **Added:** B30 (`ready`): month-end pre-fix equity-hedging flow, -sign(EU minus US equity MTD return to 16:00 London D-1), two windows
  (15:00 -> 16:00 London on D; 16:00 London D-1 -> 16:00 London D), dev only, 2 trials, p < 0.025 each, data gate first. B31 (`blocked`)
  val confirmation, earned only by a B30 SIGNAL.
- **Why this despite low power:** first mechanism in the queue that uses information outside EUR/USD prices (equity-driven hedge flow),
  and the fix is a known flow concentration point. Known weaknesses recorded in the item: ~72 dev events, no verified effect size
  (lesson R070), val ~29 events (lesson E014). Not added: Hau-Rey rebalancing (contemporaneous only), Marsh-Panagiotou-Payne
  one-minute post-fix reversal (below tradable horizon).
- **Next run:** pre-register B30 (hypothesis, methodology, record.json, registry row), add the index download to the workflow, then queue.

### 2026-11-10 R072 (unattended)
- **State:** last research-batch run 42808245508 (E033) completed and recorded (R070); no run queued or in progress; B30 is the top
  `ready` item -> protocol step 3. pytest passed (261) before any change. Local main was stale/diverged; reset to origin/main.
- **Choice:** pre-register B30 as E034 (dev only, one experiment, 2 trials: HOUR 15:00 -> 16:00 London on D, DAY 16:00 London D-1 ->
  16:00 London D), signal and rule exactly as the backlog draft (R071): position -sign(EU50 minus US500 log return from the previous
  month-end 16:00 London fix to 16:00 London on D-1), i.i.d. bootstrap, p < 0.025 per window, < 50 events -> NONE.
- **Judgement calls fixed before data (written in the methodology):** (1) holiday fallback for index quotes: latest London date up to
  5 days back with a 16:00 quote (Eurex is closed on 24/31 Dec and Good Friday, which fall on several month-ends; without it the 5%
  data gate would likely fail for calendar reasons, not data errors); (2) the anchor is the previous month-end in the EUR/USD dev set,
  so Jan 2015 is `no_prev_month_end` (dev bars only; expected n 71); (3) index data downloaded in batch.sh into data/raw_index/ (not
  data/raw, which the EUR/USD ingest globs) for 2015-2020 only; the download may fail without failing the job so the gate records
  BLOCKED; no workflow file change.
- **Outcome handling (fixed now):** SIGNAL in a window -> B31 (val confirmation, own experiment), not a LEAD yet; WEAK/NONE in both ->
  B30 closed and B31 closed unearned; BLOCKED -> 0 trials, one diagnosis/re-fetch if the cause is a download error.
- **Next run:** collect E034 when the research-batch run finishes.

### 2026-11-10 R073 (unattended)
- **State:** research-batch run 42834778439 (E034) completed, outputs committed by github-actions[bot] (2adc3fe), not yet recorded ->
  protocol step 1 (collect). pytest passed (274). Local main had diverged from origin/main (stale history); worked on a branch
  tracking origin/main (reset of local main was not permitted in this session) and pushed to origin main.
- **Decision (rule applied exactly):** index data gate ok (0 missing quotes). B30-hour NONE (mean +1.731 > 1 but CI lower -4.152, t p
  0.285); B30-day NONE (mean +3.354, CI lower -9.322, t p 0.300). B30 closed, B31 closed unearned; no re-test. No lead.
  Trials: dev 242, val 8, total 250.
- **Judgement call:** the descriptive US-only leg (DAY +23.082, t p 0.0001) is recorded as post-hoc and not acted on; it is not a
  backlog item. A future refill may consider it only as a val-only pre-registration against the unconditional-long control.
- **Next run:** no `ready` item remains -> backlog refill.

### 2026-11-10 R074 (unattended)
- **State:** last research-batch run 42834778439 (E034) completed and recorded (R073); no run queued or in progress; no `ready`
  backlog item -> protocol step 4 (refill). pytest passed (274). Local main had stale diverged history; reset to origin/main.
- **Literature pass:** opened KMW "UIP in High Frequency" (2024 WP), Lou-Polk-Skouras FMG DP 961 (2026), Marsh-Miao (2012),
  Kloks-Mattille-Ranaldo (2024); Jiang (2019) not openable. Details and UNVERIFIED markings in research/academic_studies.md and the
  backlog refill note R074.
- **Added:** B32 (daily overnight -> intraday reversal, -sign(r_on 17:05 -> 07:00 NY) x r_id 07:00 -> 16:55 NY) and B33 (same with a
  20-date summed overnight signal), one experiment, dev only, 2 trials, p < 0.025 each; B34 val confirmation blocked until earned.
  Chosen because the conditional overnight-sign statistic is uncontaminated on dev, n ~1,500 gives adequate power, and only repo price
  data are needed. Prior is weak (an FX analogue, not a published FX result).
- **For the human (no action taken):** the KMW-UIP unconditional intraday long EUR/USD (07:00 -> 17:00 ET) is a published direction
  whose dev and val are already largely seen (E009, E017, E001/E006); only the locked OOS block could test it cleanly. Same status as
  the R065 pre-ECB window. Needs a human decision; not queued.
- **Next run:** pre-register B32+B33 as E035 (hypothesis, methodology, record.json, registry row), implement with tests, queue.

### 2026-11-10 R075 (unattended)
- **State:** last research-batch run 42834778439 (E034) completed and recorded (R073); no run queued or in progress; B32 and B33
  are the top `ready` items (one experiment) -> protocol step 3. pytest passed (274) before any change. Local main was stale/diverged;
  reset to origin/main.
- **Choice:** pre-register B32+B33 as E035 (dev only, 2 trials), definitions and rule exactly as the backlog draft (R074):
  B32 -sign(r_on) and B33 -sign(O20), hold 07:00 -> 16:55 NY, block-20 bootstrap, p < 0.025 per arm, < 500 dates -> NONE.
- **Judgement calls fixed before data (in the methodology):** the 17:05 NY open quote is taken from the first bar in [17:05, 17:10) NY
  whose trading date is D; a missing 07:00 quote counts as `missing_signal` for B32 (it is both signal end and entry); B33 burn-in is
  the first 20 dev dates with a valid r_on (dev bars only, no pre-dev history).
- **Outcome handling (fixed now):** SIGNAL in an arm -> B34 (val confirmation, own experiment), not a LEAD yet; WEAK/NONE in both ->
  B32/B33 closed, B34 closed unearned, refill next.
- **Next run:** collect E035 when the research-batch run finishes.

## 2026-11-10 R076 (unattended)
- **State:** research-batch run 42865880407 (E035) completed success; outputs commit cfd1951 not yet recorded. No run queued or in progress.
- **Choice:** protocol step 1 (Collect): record E035 and apply `decide_b32` exactly. pytest 284 passed.
- **Result:** B32 NONE, B33 SIGNAL on dev. LEAD gate: condition 1 only (val confirmation not yet run) -> no LEAD, no notification.
- **Next run:** pre-register B34 (B33 arm unchanged on val, own experiment, 1 val trial, p < 0.05, O20 burn-in from val dates only;
  check val contamination: E017/E032 used other windows).

## 2026-11-10 R077 (unattended)
- **State:** last research-batch run 42865880407 (E035) completed and recorded (R076); no run queued or in progress; B34 is the only
  `ready` backlog item -> protocol step 3. pytest 284 passed before any change.
- **Choice:** pre-register B34 as E036: E035 B33 arm unchanged on the val block only (O20 burn-in from val dates, bars >= 2023-07-01 UTC
  dropped first), 1 val trial, rule = E035 rule with p < 0.05 (`decide_b34`), exactly as fixed in backlog B34 before E035 ran.
- **Judgement calls fixed before data:** MIN_EVENTS 500 kept from E035 (val ~610 tested dates expected); known-calendar check =
  results excluding FOMC statement days and month-end dates (descriptive, required in any LEAD write-up); B32 daily arm reported on val
  as descriptive only, not a trial.
- **Outcome handling (fixed now):** SIGNAL + SPEC 4 and x1.5 net > 0 -> LEAD (LEADS.md, notify, pause line, propose OOS command, no
  OOS run); otherwise B33/B34 line closed, refill next.
- **Next run:** collect E036 when the research-batch run finishes.

## 2026-11-10 R078 (unattended)
- **State:** research-batch run 42885844344 (E036) completed success; outputs committed by github-actions[bot] (69cf81e) and not yet
  recorded -> protocol step 1 (collect). No run queued or in progress. pytest 287 passed.
- **Decision:** `decide_b34` applied exactly to the val outputs: n 616, mean +0.193 (not > 1.0), CI lower -2.683, t p 0.456 -> NONE.
  LEAD condition 2 fails (cost gate also fails: SPEC 4 net -0.492, x1.5 -0.834); no notification. B33/B34 line closed per the
  pre-registered "what follows". The positive high-|O20| tercile on val is descriptive only and is not turned into a new val test.
- **Next run:** no `ready` backlog item -> refill (literature/evidence pass, 2-3 pre-registrable items).

## 2026-11-10 R079 (unattended)
- **State:** last research-batch run 42885844344 (E036) completed and recorded (R078); no run queued or in progress (latest 5 runs all
  completed success). No `ready` backlog item (B6, B12, B13 blocked; B7, B8 parked) -> protocol step 4 (refill). pytest 287 passed.
- **Housekeeping:** the workspace clone's local `main` had diverged from origin (stale pre-R003 history); reset to origin/main
  (6785a44), old local state kept as local branch `old-local-main`. No remote history touched.
- **Choice:** relative equity performance -> next-day EUR/USD (B35 daily, B36 20-date smoothed, one experiment, 2 dev trials;
  B37 val confirmation blocked). Reason: price-only EUR/USD timing lines keep failing (E019-E036); this uses a second data source the
  runner already downloads (E034) and a published mechanism with a stated sign (Hau & Rey 2006, abstract opened). Weak prior stated:
  the published relation is contemporaneous; the lag is our extension, effect size unknown.
- **Not added:** a canonical moving-average rule (would mostly re-test B16 TSMOM, NONE); minute-scale FX lead-lag (below tradable
  horizon after SPEC 4 costs).
- **Next run:** pre-register B35+B36 as E037 (reuse E034 index loader/download script; data gate first).

## 2026-11-10 R080 (unattended)
- **State:** last research-batch run 42885844344 (E036) completed and recorded (R078); no run queued or in progress (latest 5 runs all
  completed success). Top `ready` backlog items: B35 + B36 (one experiment) -> protocol step 3 (next experiment). pytest passed
  before changes (287) and after (299).
- **Choice:** pre-register B35 + B36 as E037 (dev only, 2 trials, p < 0.025 each, block-20 bootstrap, index data gate first), rule
  and parameters exactly as drafted in the backlog (R079). Implementation choices fixed now, before data: date list = Mon-Fri EUR/USD
  dev trading dates; data gate counts dev dates with no 16:00 London quote in either index; FOMC exclusion (descriptive) = D is a
  statement date; month-end exclusion (descriptive) = D or next date is a month-end.
- **Reuse:** E034 index loader (`month_end_hedging.load_index`, `london_quotes`) and download script; E035 statistic and rule
  (`evaluate_b32`/`decide_b32`, identical thresholds).
- **Next run:** collect E037 when the research-batch run finishes.

## 2026-11-10 R081 (unattended)
- **State:** research-batch run 42915756793 (E037) completed success; outputs committed by github-actions[bot] (b92e783) and not yet
  recorded -> protocol step 1 (collect). No run queued or in progress. pytest 299 passed.
- **Decision:** data gate ok (28/1561 dates missing an index quote, 1.8%). `decide_b35` applied exactly: B35 n 1509, mean +1.268,
  CI lower -1.411, t p 0.191 -> NONE; B36 n 1482, mean -0.88 -> NONE. LEAD condition 1 fails; no notification. B35/B36 closed and
  B37 closed unearned per the pre-registered "what follows". Descriptive terciles/years not turned into new tests.
- **Next run:** no `ready` backlog item -> refill (literature/evidence pass, 2-3 pre-registrable items).

## 2026-11-11 R082 (unattended)
- **State:** last research-batch run 42915756793 (E037) completed and recorded (R081, ae4a183); no run queued or in progress (latest 5
  runs all completed success). No `ready` backlog item (B6, B12, B13 blocked; B7, B8 parked) -> protocol step 4 (refill). pytest 299
  passed. Workspace clone was on a detached HEAD; checked out `main` and pulled (no remote history touched).
- **Choice:** B38 intraday momentum into the 17:00 NY spot roll (sign(17:00 -> 16:25 NY) x 16:25 -> 16:55 NY, dev, 1 trial, B13 rule
  unchanged) + B39 val confirmation (blocked). Reason: lesson R081 says to prefer published *lagged* effects; Baltussen et al. (2021) is
  one that covers currencies, and B13 is blocked only on the CME settlement time. The 17:00 NY roll needs no external source. One
  variable changed vs B13 (anchor). Weak prior stated: convention mismatch (futures close vs spot roll) and a 1-pip bar on a 30-min hold.
- **Not added:** COT positioning (Klitgaard-Weir 2004: no weekly predictability); Ranaldo Thursday / holiday effects (home-hours line
  closed on val by E017; holiday numbers UNVERIFIED).
- **Next run:** pre-register B38 as E038 (dev only).

## 2026-11-11 R083 (unattended)
- **State:** last research-batch run 42915756793 (E037) completed and recorded in R081; no run queued or in progress. pytest 299
  passed before changes. Top `ready` backlog item: B38 -> protocol step 3 (next experiment).
- **Decision:** pre-register B38 as E038 (dev only, 1 trial), parameters and rule exactly as fixed in the R082 backlog entry (B13
  rule: mean > 1.0 pip AND block-20 bootstrap CI lower > 0 AND one-sided binomial p < 0.05; < 500 dates -> NONE). Parent E016
  (anchor changed only).
- **Implementation:** `fxresearch.roll_momentum` (reuses `overnight_reversal.evening_quotes` for the 17:00 NY start quote of
  trading date D and `vol_state_fix.ny_quotes` for 16:25/16:55 NY); exclusion order missing_start, missing_entry, zero_signal,
  missing_exit, entry_skipped_spread; Mon-Fri trading dates only (weekend artefacts counted). 9 new tests (no look-ahead,
  random-walk SIGNAL rate, quote timing incl. next-date reading, rule thresholds); synthetic smoke ok.
- **Next run:** collect E038 when the research-batch run finishes.

## 2026-11-11 R084 (unattended)
- **State:** research-batch run 42939744082 (E038) completed success; outputs committed by github-actions[bot] (64780e4) and not yet
  recorded -> protocol step 1 (collect). No run queued or in progress. pytest 308 passed.
- **Decision:** `decide_b38` applied exactly: n 1542 (>= 500), mean +0.255 (not > 1.0), CI lower 0.023 (> 0), binomial p 0.06924
  (not < 0.05) -> WEAK. LEAD condition 1 fails (and SPEC 4 net -0.425); no notification. B38 closed WEAK, B39 closed unearned per
  the pre-registered "what follows". Descriptive slices (EDT, mid |r1| tercile) not turned into new tests.
- **Next run:** no `ready` backlog item -> refill (literature/evidence pass, 2-3 pre-registrable items).

## 2026-11-11 R085 (unattended)
- **State:** last research-batch run 42939744082 (E038) completed and recorded (R084, ddcd239); no run queued or in progress (latest 5
  runs all completed success). No `ready` backlog item (B6, B12, B13 blocked; B7, B8 parked) -> protocol step 4 (refill). pytest 308
  passed. Workspace clone was on a detached HEAD; checked out `main` and pulled.
- **Choice:** B40 (10-date hold) + B41 (next-date hold): Treasury-auction demand shock -> EUR/USD continuation, signal = sign of the
  EUR/USD move T-10 -> T+10 min around the competitive close, dev, one experiment, 2 trials, p < 0.025 each; B42 val confirmation
  (blocked). Reason: Krohn-Vala-Uthemann-Yang (2025) report a published *lagged* USD response (lessons R081) over a multi-day horizon
  with a large-SD target (lesson R084), on ~70 events a year; needs only an official auction calendar (Fiscal Data API, phase 1 on the
  runner, gate and stop rule fixed in the backlog). The paper's Treasury-futures shock cannot be measured on most of dev (Dukascopy
  US T-Bond CFD minute data start 2018-12-18), so the EUR/USD window move is the stated proxy.
- **Not added:** Raza et al. weekly momentum (re-tests B16 with a shorter lookback; E019 requires fresh data + human decision);
  Valentin post-ECB drift (equities); Fanta ECB communication (no lasting EUR/USD move); Kloks et al. (swaps); EXFormer (ML model);
  KMW EUR window means (all windows seen on dev/val; OOS only, human decision).
- **Next run:** pre-register B40+B41 as E039 (phase 1 auction-calendar fetch on the runner first).

## 2026-11-11 R086 (unattended)
- **State:** last research-batch run 42939744082 (E038) completed and recorded (R084); no run queued or in progress (latest 5 runs all
  completed success). Top `ready` items: B40 + B41 (one experiment). pytest 308 passed before changes, 318 after (10 new tests).
  Workspace clone was on a detached HEAD; checked out `main` and pulled.
- **Choice:** pre-register B40+B41 as E039 (Treasury coupon-auction demand shock -> EUR/USD continuation, dev only, 2 trials,
  p < 0.025 each, block-20 bootstrap, < 150 events NONE). Rule, gate and stop rule exactly as fixed in the backlog (R085); no change.
  Phase 1 (auction calendar from the Fiscal Data API, dev dates only) runs on the runner in the same batch; the run script reads the
  fetch status and gate and records BLOCKED (0 trials) on failure. ustbondtrusd 2019-2020 download is descriptive only.
- **Next run:** collect the research-batch outputs for E039 (or diagnose phase 1 if BLOCKED; parser may be fixed once).

## 2026-11-11 R087 (unattended)
- **State:** research-batch run 42960104359 (E039) completed success; outputs committed by github-actions[bot] (a04cc2c), not yet
  recorded. No run queued or in progress. Workspace clone was on a detached HEAD; checked out `main` and pulled.
- **Choice:** collect E039 (protocol priority 1). Applied `treasury_auction.decide` exactly as pre-registered (R086): calendar gate
  pass; B40 NONE, B41 NONE. No rule or threshold changed.
- **Action:** E039 recorded; B40/B41 `done`, B42 closed unearned (0 trials). Trials dev 249, val 9, total 258. No lead, no
  notification.
- **Next run:** no `ready` backlog item -> backlog refill.

## 2026-11-11 R088 (unattended)
- **State:** last research-batch run 42960104359 (E039) completed and recorded (R087, 868e9f4); no run queued or in progress (latest 5
  runs all completed success). No `ready` backlog item (B6, B12, B13 blocked; B7, B8 parked) -> protocol step 4 (refill). pytest 318
  passed. Workspace clone was on a detached HEAD; checked out `main` and pulled.
- **Choice:** B43 post-FOMC reversal of the pre-statement drift (-sign(16:00 NY t-1 -> 13:55 NY t) x 02:00 -> 14:00 NY t+1, dev, 1
  trial, p < 0.05, < 40 events NONE) with B44 val confirmation (blocked), and B45 lagged daily WTI return -> next-day EUR/USD (sign(O) x
  16:05 London D -> 16:00 London D+1, dev, 1 trial, block-20 bootstrap, oil gate first). Reason: both rest on a *published lagged*
  effect (lesson R081) and B45 has a source-market signal over the full dev span (lesson R087). B43 ranked first: USD-specific
  event, target window unseen on dev/val; it is underpowered (48 events), stated in its power note.
- **Not chosen:** Chen-Hsu next-day stock-return differentials (already B35/E037), Stavrakeva-Tang (surprise data unavailable),
  Bae-Da-Zurita (equity returns), monthly cross-sectional papers.
- **Next run:** pre-register B43 as E040.

## 2026-11-11 R089 (unattended): pre-register B43 as E040
- **State:** last research-batch run 42960104359 completed and recorded (E039, R087); nothing queued or in progress; R088 refill left
  B43 and B45 `ready`.
- **Chosen:** B43 (top `ready` item): post-FOMC reversal of the pre-statement drift in the 12-24 h window (Lee & Wang 2025, abstract
  only). Pre-registered exactly as drafted in the backlog (rule, thresholds, windows unchanged); added a descriptive non-FOMC
  Wednesday control (same rule) that does not enter the decision. 1 dev trial.
- **Next run:** collect the E040 batch output; B45 stays `ready`.

## 2026-11-11 R090 (unattended)
- **State:** research-batch run 42980196892 (E040) completed success; outputs committed by github-actions[bot] (e5d07ab), not yet
  recorded. No run queued or in progress. Workspace clone was on a detached HEAD; checked out `main` and pulled. pytest 325 passed.
- **Choice:** collect E040 (protocol priority 1). Applied `post_fomc_reversal.decide_b43` exactly as pre-registered (R089): NONE.
  No rule or threshold changed.
- **Action:** E040 recorded; B43 `done`, B44 closed unearned (0 trials). Trials dev 250, val 9, total 259. No lead, no notification.
- **Next run:** pre-register B45 (top `ready` item) as E041.

## 2026-11-11 R091 (unattended)
- **State:** last research-batch run 42980196892 (E040) completed and recorded (R090); no run queued or in progress (latest 5 runs all
  completed success). Top `ready` backlog item: B45 -> protocol step 3 (next experiment). pytest passed before changes (325) and
  after (336).
- **Choice:** pre-register B45 as E041 (dev only, 1 trial, p < 0.05, block-20 bootstrap, WTI data gate first), rule and parameters
  exactly as drafted in the backlog (R088). Implementation choices fixed now, before data: date list = Mon-Fri EUR/USD dev trading
  dates (E037); a non-positive WTI bid/ask counts as an invalid quote (`missing_oil_quote`); gate denominator = dev dates with a
  previous date; exclusion order burn_in, missing_oil_quote, zero_signal, oil_jump, missing_entry, missing_exit, entry_skipped_spread.
- **Reuse:** E034 `load_index` / `london_quotes`, E037 `fx_dates` / quote helpers and trade convention, E036 rule (`decide_b34`:
  identical thresholds, p < 0.05). New download script `scripts/download_dukascopy_oil.sh` (`lightcmdusd`, raw files git-ignored).
- **Next run:** collect E041 when the research-batch run finishes.

## 2026-11-11 R092 (unattended)
- **State:** research-batch run 42996346127 (E041) completed success; outputs committed by github-actions[bot] (77c2f21), not yet
  recorded. No run queued or in progress. Workspace clone was on a detached HEAD; checked out `main` and pulled. pytest 336 passed.
- **Choice:** collect E041 (protocol priority 1). Applied `oil_lag.decide_b45` exactly as pre-registered (R091): NONE (mean > 1 pip
  but CI lower -0.513 < 0 and t p 0.0555 not < 0.05, so not SIGNAL and not WEAK). No rule or threshold changed; the post-hoc
  high-|O| tercile is recorded as descriptive only.
- **Action:** E041 recorded; B45 `done`. Trials dev 251, val 9, total 260. No lead, no notification.
- **Next run:** no `ready` item -> backlog refill (literature pass, 2-3 new items).

## 2026-11-11 R093 (unattended)
- **State:** last research-batch run 42996346127 (E041) completed and recorded (R092); no run queued or in progress (latest 5 runs all
  completed success). No `ready` backlog item (B6, B12, B13 blocked; B7, B8 parked) -> protocol step 4 (refill). pytest 336 passed.
  Workspace clone was on a detached HEAD; checked out `main` and pulled.
- **Choice:** B46 lagged daily gold return -> next-day EUR/USD (s = -sign(G), G = ln XAU/USD 16:00 London D / previous date; hold
  16:05 London D -> 16:00 London D+1; dev, 1 trial, E041 rule: mean > 1 pip, block-20 CI lower > 0, t p < 0.05; gold gate first) with
  B47 val confirmation (blocked). Reason: published lagged daily gold -> FX (Apergis 2014, AUD/USD) and a source series over all of
  dev (lessons R081, R087). Sign fixed from the paper's printed short-run coefficients, not from E041 (which would favour the opposite
  sign). Weak prior stated in the item.
- **Not chosen:** Basnarkov et al. 1-minute cross-pair leads (absent for currencies, untradable at 1 minute), Ranaldo German-holiday
  reversal (~35 dev events, lesson R090), KMW 2021 fix windows (already tested).
- **Trials:** unchanged (dev 251, val 9, total 260).
- **Next run:** pre-register B46 as E042.

## 2026-11-11 R094 (unattended)
- **State:** last research-batch run 42996346127 (E041) completed and recorded (R092); no run queued or in progress (latest 5 runs all
  completed success). Top `ready` backlog item: B46 -> protocol step 3 (next experiment). pytest 336 passed before changes, 348 after.
- **Choice:** pre-register B46 as E042 (dev only, 1 trial, p < 0.05, block-20 bootstrap, gold data gate first), rule, sign and
  parameters exactly as drafted in the backlog (R093). Parent E041; one variable changed (source market WTI -> XAU/USD, with the
  paper's sign). Instrument id `xauusd` checked in the dukascopy-node 1.51.1 package metadata (minute candles from 2003-05-05).
- **Implementation choices fixed now, before data:** `gold_lag.build_days` reuses `oil_lag.build_days` (same dates, quotes,
  exclusion order, |x| > 0.10 guard) with renamed columns/exclusions and position -sign(G); corr(G, E041 O) uses the committed
  `E041_days.csv` with |O| <= 0.10 (descriptive only).
- **Next run:** collect E042 when the research-batch run finishes.

## 2026-11-11 R095 (unattended)
- **State:** research-batch run 43021489775 (E042) completed success; outputs committed by github-actions[bot] (4d2b887), not yet
  recorded. No run queued or in progress. Workspace clone was on a detached HEAD; checked out `main` and pulled. pytest 348 passed.
- **Choice:** collect E042 (protocol priority 1). Applied `gold_lag.decide_b46` exactly as pre-registered (R094): NONE (mean -1.407
  < 0, so neither SIGNAL nor WEAK). No rule or threshold changed; the opposite-sign continuation mean is recorded as descriptive only.
- **Action:** E042 recorded; B46 `done`, B47 closed unearned (0 trials). Trials dev 252, val 9, total 261. No lead, no notification.
- **Next run:** no `ready` item -> backlog refill (literature pass, 2-3 new items).

## 2026-11-11 R096 (unattended)
- **State:** research-batch run 43021489775 (E042) recorded in R095; latest 5 runs all completed success, none queued or in progress.
  No `ready` backlog item -> protocol step 4 (refill). pytest 348 passed.
- **Literature pass:** opened (web-fetch) Xiao-Yin-Zhao 2020 JFR (abstract + intro), Frömmel-Han-Van Gysegem 2015 EMFT (abstract),
  Erdemlioglu-Laurent-Neely 2012 FRB StL WP (method), Kumar 2015 IJMF, Ştefănescu-Dumitriu 2020 MPRA, Vasileiou 2024, Aydoğan-Booth
  2003 (abstracts), Caporin-Shahzad (PDF). Entries in research/academic_studies.md.
- **Choice:** add B48 (post-jump reversal: 5-min Lee-Mykland jumps, K 270, alpha 0.01 threshold 5.395, |r| >= 5 pips, fade
  -sign(r) from t+10 to t+70 min, dev, 1 trial, date-cluster bootstrap, p < 0.05, < 300 events NONE) and B49 val confirmation
  (blocked). New event-time family with a large sample and no external data; lesson R095 says no more lagged daily cross-market items.
- **Not chosen:** turn-of-month/year (INR/RON/ZAR/TRY only; ~72 dev events; lesson R090), volatility-only jump papers.
- **Trials:** unchanged (dev 252, val 9, total 261).
- **Next run:** pre-register B48 as E043.

## 2026-11-11 R097 (unattended)
- **State:** latest research-batch run 43021489775 (E042) completed success and was recorded in R095; none queued or in progress.
  Clone was on a detached HEAD; checked out `main` and pulled. pytest 348 passed before any change.
- **Choice:** protocol step 3, top `ready` item B48 (post-jump reversal) -> E043. Pre-registered (hypothesis.md, methodology.md,
  record.json, registry row) before any run on real data; rule copied unchanged from the backlog draft (R096).
- **Implementation choices fixed now, before data:** trading-time 5-min grid (weekend closure removed, holidays kept as missing);
  sigma = mean of valid adjacent |r| products over the previous 269 returns (>= 90% valid); roll window [16:55, 17:55) NY; week open
  = first valid quote after the weekend gap; only tested events block later jumps (`inside_hold`); date-cluster bootstrap by the
  trading date of the jump slot.
- **Action:** `post_jump.py`, `run_e043_post_jump.py`, 11 tests (359 pass); synthetic smoke NONE. batch.sh queues E043 (dev only).
  Backlog B48 `running`. Trials unchanged until it runs (dev 252, val 9, total 261).
- **Next run:** collect E043 when the research-batch run finishes.

## 2026-11-11 R098 (unattended)
- **State:** research-batch run 43050165053 (E043) completed success; outputs committed by github-actions[bot] (6f57ad1), not yet
  recorded. No run queued or in progress. Workspace clone was on a detached HEAD; checked out `main` and pulled.
- **Choice:** collect E043 (protocol priority 1). Applied the pre-registered B48 rule exactly (R097): NONE (mean -0.693 < 0, so
  neither SIGNAL nor WEAK). No rule or threshold changed; the skipped-bar reversal and continuation mean are descriptive only.
- **Action:** E043 recorded; B48 `done`, B49 closed unearned (0 trials). Trials dev 253, val 9, total 262. No lead, no notification.
  pytest not re-run (no code change, no experiment run this step; the full suite exceeded the 2-minute shell limit).
- **Next run:** no `ready` item -> backlog refill (literature pass, 2-3 new items).

## 2026-11-11 R099 (unattended)
- **State:** latest research-batch run 43050165053 (E043) completed success and was recorded in R098; none queued or in progress.
  Clone was on a detached HEAD; checked out `main` and reset to origin/main. pytest 359 passed. No `ready` backlog item.
- **Choice:** protocol step 4, refill. Literature pass on a family not yet tried: higher moments of the intraday return distribution
  (lessons R081/R095: need a published forward relation and no more lagged cross-market daily signals; R098: no hour-scale post-move
  drift, so the signal is the distribution shape, not the move).
- **Sources opened:** Jiang-Han-Yin 2019 (NAJEF, abstract), Gkillas-Gupta-Pierdzioch 2019 (Physica A, abstract), Hoque-Le-Hassan 2020
  (IMFI, PDF). Only Jiang et al. relate skewness to future currency returns (positive sign); measure and horizon UNVERIFIED.
- **Action:** added B50 (daily realized skewness from 5-min mid returns, s = sign(RS(D)), hold 20:00 NY -> 16:55 NY next date, dev, 1
  trial, E041 rule) and B51 (val confirmation, blocked). Not added: vol-forecast and options-smirk papers (reasons in refill note R099).
- **Trials:** unchanged (dev 253, val 9, total 262).
- **Next run:** pre-register B50 as E044.

## 2026-11-11 R100 (unattended)
- **State:** latest research-batch run 43050165053 (E043) completed success and was recorded in R098; none queued or in progress.
  Clone was on a detached HEAD; checked out `main` and pulled. Top `ready` backlog item: B50.
- **Choice:** protocol step 3, pre-register B50 as E044 (only ready item; new family, price data only, no download).
- **Action:** hypothesis/methodology/record.json written before any run; rule unchanged from the backlog draft (= E041 rule).
  `realized_skew.py`, `run_e044_realized_skew.py`, 10 tests (369 pass, incl. no-look-ahead and pooled random-walk no-edge tests; a
  single random-walk seed gave a chance SIGNAL, so the no-edge test pools 4 seeds). Synthetic smoke NONE. batch.sh queues E044 (dev
  only). Backlog B50 `running`. Trials unchanged until it runs (dev 253, val 9, total 262).
- **Next run:** collect E044 when the research-batch run finishes.

## 2026-11-11 R101 (unattended)
- **State:** research-batch run 43078625073 (E044) completed success; outputs committed by github-actions[bot] (1587b7d), not yet
  recorded. No run queued or in progress. Workspace clone was on a detached HEAD; checked out `main` and reset to origin/main.
- **Choice:** collect E044 (protocol priority 1). Applied the pre-registered B50 rule exactly (R100): NONE (mean -0.183 < 0, so
  neither SIGNAL nor WEAK). No rule or threshold changed; tercile and 1-min results are descriptive only.
- **Action:** E044 recorded; B50 `done`, B51 closed unearned (0 trials). Trials dev 254, val 9, total 263. No lead, no notification.
- **Next run:** no `ready` item -> backlog refill (literature pass, 2-3 new items).

## 2026-11-11 R102 (unattended)
- **State:** latest research-batch run 43078625073 (E044) completed success and was recorded in R101; none queued or in progress.
  Clone was on a detached HEAD; checked out `main` at origin/main. pytest 369 passed. No `ready` backlog item.
- **Choice:** protocol step 4, refill. Literature pass for a family not yet tried (intraday TSMOM beyond equities, price anchors /
  52-week high, prospect-theory value). Opened sources were cross-sectional, monthly or equity-only (refill note R102). newyorkfed.org
  and ideas.repec.org fetches failed on a fetch-permission timeout; not retried.
- **Action:** added B52 from the already VERIFIED Osler (2003) abstract: the take-profit arm (reversal after a rejected touch of a 00/50
  level), which B15/E018 explicitly left for its own pre-registration; dev usable because rejected touches are disjoint from E018's
  close crossings. Prior weak (E018 control comparison, lesson R033). B53 = val confirmation (blocked until B52 SIGNAL).
- **Trials:** unchanged (dev 254, val 9, total 263).
- **Next run:** pre-register B52 as E045.

## 2026-11-11 R103 (unattended)
- **State:** latest research-batch run 43078625073 (E044) completed success and was recorded in R101; none queued or in progress.
  Clone was on a detached HEAD; checked out `main` and pulled. Top `ready` backlog item: B52.
- **Choice:** protocol step 3, pre-register B52 as E045 (only ready item; parent E018, one variable changed: the event; price data
  only, no download).
- **Action:** hypothesis/methodology/record.json written before any run; rule unchanged from the backlog draft (= E043 thresholds).
  Implementation choices fixed now: exact tie between an up- and a down-touch level on one bar -> up-touch level; "crossed by close"
  counts every level a bar's close-to-close move crosses; trades reuse E018 `build_trades` unchanged (its skip order).
  `round_touch.py`, `run_e045_round_touch.py`, 13 tests (incl. no-look-ahead and pooled random-walk no-edge). Synthetic smoke NONE.
  batch.sh queues E045 (dev only). Backlog B52 `running`. Trials unchanged until it runs (dev 254, val 9, total 263).
- **Next run:** collect E045 when the research-batch run finishes.

## 2026-11-11 R104 (unattended)
- **State:** research-batch run 43103436725 (E045) completed success; outputs committed by github-actions[bot] (684336c), not yet
  recorded. No run queued or in progress. Workspace clone was on a detached HEAD; checked out `main` and reset to origin/main.
  pytest 382 passed.
- **Choice:** collect E045 (protocol priority 1). Applied the pre-registered B52 rule exactly (R103): NONE (mean -0.71 < 0, so
  neither SIGNAL nor WEAK). No rule or threshold changed; control-level, side, horizon and calendar cells are descriptive only.
- **Judgement call:** the control-level fade (23/73) is positive with CI > 0 (+1.608). Not queued: it is a control cell, post-hoc,
  and contradicts the round-number mechanism rather than supporting it (lesson R076).
- **Action:** E045 recorded; B52 `done`, B53 closed unearned (0 trials). Trials dev 255, val 9, total 264. No lead, no notification.
- **Next run:** no `ready` item -> backlog refill (literature pass, 2-3 new items).

## 2026-11-11 R105 (unattended)
- **State:** origin/main at cd9b59f (E045 recorded). Last research-batch run 43103436725 completed and recorded; nothing queued or in
  progress. No `ready` backlog item -> refill (protocol step 4).
- **Literature pass:** Osler (2002) SR 150 full-text (partial verbatim) and Kloks-Mattille-Ranaldo (2024) opened; one extended search.
  Details in research/backlog.md "Refill note R105" and research/academic_studies.md.
- **Judgement call (deviation from "add 2-3 items"):** no candidate cleared the bar for a pre-registered trial. The one concrete new
  design (Osler-faithful confirmed round-number crossing) has a published effect (~0.7 bp, relative to arbitrary levels, inside the
  first 15 minutes) that is below the 1-pip rule and costs by construction; previous-day-high/low stops and quarter-end funding have no
  verified spot-direction basis. Adding them would spend trials (264 so far) on tests that cannot pass, which weakens every later
  result. Added a refill note instead; 0 trials used.
- **For the human (no action required now; not a lead):** the price-only queue appears exhausted on dev. Remaining published
  mechanisms need one of: (1) a sanctioned economic-release calendar with timestamps and consensus (unblocks B6/B12 and announcement-day
  carry, KMW-UIP); (2) a FRED API key as an Actions secret or another approved release-date source; (3) fed funds futures / OIS data;
  (4) FX options data; (5) a decision on using the locked OOS block for already-seen windows (KMW pre-ECB, B7). Until one is supplied,
  refill runs will keep searching for free downloadable sources of these.
- **Next run:** if still nothing `ready`, refill pass focused on a free, runner-downloadable release-date source (verified links only).

## 2026-11-12 R106 (unattended)
- **State:** origin/main at 3070c18 (R105). Last research-batch run 43103436725 completed and recorded (E045); nothing queued or in
  progress. No `ready` backlog item -> refill (protocol step 4), focused on a release-date source as R105 asked.
- **Result:** all source fetches (ECB EA-MPD + Altavilla et al. 2019 DOI; ALFRED/FRED; BLS; DOL) failed with fetch-permission
  timeouts; workspace proxy also 403s these hosts. Nothing verified, so no item added (rule 3). Details in backlog "Refill note R106".
- **Not a lead, not a pipeline failure** (research-batch itself is healthy); no notification. Human-decision list from R105 unchanged.

## 2026-11-12 R107 (unattended)
- **State:** origin/main at dceeace (R106). Last research-batch run 43103436725 completed and recorded (E045); nothing queued or in
  progress. No `ready` backlog item -> refill (protocol step 4).
- **Result:** retried ECB EA-MPD file, ECB meeting calendar, ECB press-conference index and FOMC 2016 page: all fetch-permission
  timeouts, nothing verified. Repo check: runner reached federalreserve.gov (FOMC dates) but bls.gov 403 and cmegroup.com timed out;
  an ECB-meeting test would be below the R090 power floor anyway. No item added, 0 trials. Details in backlog "Refill note R107".
- **Not a lead, not a pipeline failure;** no notification. Third refill run in a row without an item: further hourly refills are
  unlikely to add anything until the human answers the R105 decision list.

## 2026-11-12 R108 (unattended)
- **State:** origin/main at 0bc2baf (R107). Last research-batch run 43103436725 completed and recorded (E045); nothing queued or in
  progress. No `ready` backlog item -> refill (protocol step 4).
- **Why this angle:** R105-R107 exhausted price-only families and release-date sources; FX option-expiry pinning is a published-style
  mechanism not yet considered in the repo.
- **Result:** only a 2019 KTH bachelor-thesis abstract was readable; the effect needs strike/notional expiry data the repo lacks.
  No item added, 0 trials. Details in backlog "Refill note R108". Added to the R105 human data list: option-expiry notional by strike.
- **Not a lead, not a pipeline failure** (research-batch healthy); no notification.

## 2026-11-12 R109 (unattended)
- **State:** origin/main at 7d76fed (R108). Last research-batch run 43103436725 completed and recorded (E045); nothing queued or in
  progress. No `ready` backlog item -> refill (protocol step 4).
- **Why this angle:** release-date sources stay blocked, but the FOMC date file (validated in E013) is in the repo. The FOMC-cycle
  pattern (Cieslak-Morse-Vissing-Jorgensen) partitions ~1,200 dev dates, so it clears the R090 power floor that killed event-only
  FOMC/ECB tests, and it is distinct from the statement-day effect (week 0 excluded).
- **Result:** paper draft opened (partial verbatim, equities only, no FX result). Added B54 (even vs odd FOMC-cycle weeks, long
  EUR/USD in weeks 2/4/6, short in -1/1/3/5, 20:00 -> 16:55 NY, dev, 1 trial, E041 rule) and B55 val confirmation (blocked). The
  FX sign is our extension and is stated as such. 0 trials (dev 255, val 9, total 264).
- **Not a lead, not a pipeline failure;** no notification. Next run: pre-register B54 as E046.

## 2026-11-12 R110 (unattended)
- **State:** latest research-batch run 43103436725 (E045) completed success and was recorded in R104; none queued or in progress.
  Clone was on a detached HEAD; checked out `main` and pulled. Top `ready` backlog item: B54.
- **Choice:** protocol step 3, pre-register B54 as E046 (only ready item; calendar + price data in repo, no download).
- **Action:** hypothesis/methodology/record.json written before any run; cycle, sign, hold and rule unchanged from the backlog draft
  (= E041/E044 rule). `fomc_cycle.py`, `run_e046_fomc_cycle.py`, 11 tests (incl. price-independence of positions and pooled
  random-walk no-edge). Synthetic smoke NONE (28 dates). batch.sh queues E046 (dev only). Backlog B54 `running`. Trials unchanged
  until it runs (dev 255, val 9, total 264).
- **Next run:** collect E046 when the research-batch run finishes.

## 2026-11-12 R111 (unattended)
- **State:** research-batch run 43155068137 (E046) completed success; outputs committed by github-actions[bot] (2d401c7), not yet
  recorded. No run queued or in progress. Clone was on a detached HEAD; checked out `main` and pulled. pytest 393 passed.
- **Choice:** collect E046 (protocol priority 1). Applied the pre-registered B54 rule exactly (R110): NONE (mean +1.152 > 1 pip, but
  CI lower -2.517 < 0 and t p 0.2265 > 0.05, so neither SIGNAL nor WEAK). No rule or threshold changed.
- **Judgement call:** week 1 long -7.167 and week 5 long +8.182 are descriptive cells, post-hoc; not queued (lesson R076).
- **Action:** E046 recorded; B54 `done`, B55 closed unearned (0 trials). Trials dev 256, val 9, total 265. No lead, no notification.
- **Next run:** no `ready` item -> backlog refill (literature pass, 2-3 new items).

## 2026-11-12 R112 (unattended)
- **State:** last research-batch run 43155068137 completed success and is recorded (E046, R111). No run queued or in progress. No
  `ready` backlog item. Clone on detached HEAD at origin/main; checked out `main`, fast-forwarded. pytest not run (no experiment this
  run; the install + test call hit the 2-minute tool timeout).
- **Choice:** refill pass (protocol priority 4). Angle: FOMC minutes releases (date set not yet used; official release dates already
  in the runner's saved Fed HTML). Opened Rosa (2013) FRBNY EPR in full.
- **Judgement call:** no item added. Rosa gives volatility/volume only (no sign, no drift, effect declining since 2008); with ~48 dev
  events a continuation test is below the R090 power floor without a published effect. Recorded as refill note R112.
- **Next run:** if still no `ready` item, refill again; the human-decision list (R105) remains the main unblocker.

## 2026-11-12 R113 (unattended)
- **State:** origin/main at 4835c16 (R112). Last research-batch run 43155068137 completed success and is recorded (E046). No run queued
  or in progress. No `ready` backlog item. pytest not run (no experiment this run).
- **Choice:** refill pass (protocol priority 4). Angle: daily dollar-factor / cross-currency predictability for EUR/USD.
- **Judgement call:** no item added; the search returned only already-tested KMW work, an equity paper and a monthly cross-sectional
  currency paper. Recorded as refill note R113. Not a lead, not a pipeline failure; no notification.
- **Next run:** if still no `ready` item, refill again; the human-decision list (R105) remains the main unblocker.

## 2026-11-12 R114 (unattended)
- **State:** origin/main at cd6310f (R113). Last research-batch run 43155068137 completed success and is recorded (E046). No run queued
  or in progress. No `ready` backlog item. pytest not run (no experiment this run).
- **Choice:** refill pass (protocol priority 4). Angle: DST transition calendar (EUR/USD has asynchronous US/EA switch dates).
- **Judgement call:** no item added; Nower (2024) verified, but the effect (~10 bp on weekly averages vs month-year FE, weakest for USD)
  is far below what ~24 dev events can detect (R090). Recorded as refill note R114. Not a lead, not a pipeline failure; no notification.
- **Next run:** if still no `ready` item, refill again; the human-decision list (R105) remains the main unblocker.

## 2026-11-12 R115 (unattended)
- **State:** origin/main at 86e8518 (R114). Last research-batch run 43155068137 completed success and is recorded (E046). No run queued
  or in progress. No `ready` backlog item. pytest not run (no experiment this run).
- **Choice:** refill pass (protocol priority 4). Angles: region-of-trading-hours USD returns; same-time-of-day return persistence in FX.
- **Judgement call:** no item added; both searches returned only families already tested or equity-only work. Recorded as refill note
  R115. Not a lead, not a pipeline failure; no notification.
- **Next run:** if still no `ready` item, refill again; the human-decision list (R105) remains the main unblocker.

## 2026-11-12 R116 (unattended)
- **State:** origin/main at bd1f213 (R115). Last research-batch run 43155068137 completed success and is recorded (E046). No run queued
  or in progress. No `ready` backlog item. pytest not run (no experiment this run).
- **Choice:** refill pass (protocol priority 4). Angle: spread / liquidity-shock states as an EUR/USD direction signal.
- **Judgement call:** no item added; only FX spread-determinant work, already-tested families and one equity tick-size paper
  (Albuquerque-Song-Yao 2017, opened) were found. Recorded as refill note R116. Not a lead, not a pipeline failure; no notification.
- **Next run:** if still no `ready` item, refill again; the human-decision list (R105) remains the main unblocker.

## 2026-11-12 R117 (unattended)
- **State:** origin/main at fb1c773 (R116). Last research-batch run 43155068137 completed success and is recorded (E046). No run queued
  or in progress. No `ready` backlog item. pytest not run (no experiment this run).
- **Choice:** refill pass (protocol priority 4). Angles: lagged VIX / risk-off changes and lagged US-German yield-differential changes
  as next-day EUR/USD signals.
- **Judgement call:** no item added; searches returned only a non-peer-reviewed student piece, news/blog pages, a contemporaneous
  yield-level paper and already-tested KMW work; the lagged cross-asset family is NONE three times (E037, E041, E042). Recorded as
  refill note R117. Not a lead, not a pipeline failure; no notification.
- **Next run:** if still no `ready` item, refill again; the human-decision list (R105) remains the main unblocker.

## 2026-11-12 R118 (unattended)
- **State:** origin/main at e578c3b (R117). Last research-batch run 43155068137 completed success and is recorded (E046). No run queued
  or in progress. No `ready` backlog item. pytest not run (no experiment this run).
- **Choice:** refill pass (protocol priority 4). Angle: intraday lead-lag from rates (Bund / US Treasury futures, yields) to EUR/USD.
- **Judgement call:** no item added; the one paper opened (EFMA 2013 jumps/cojumps) is contemporaneous only, the other candidate was
  not openable. Recorded as refill note R118. Not a lead, not a pipeline failure; no notification.
- **Next run:** if still no `ready` item, refill again; the human-decision list (R105) remains the main unblocker.

## 2026-11-12 R119 (unattended)
- **State:** origin/main at fe4c68e (R118). Last research-batch run 43155068137 completed success and is recorded (E046). No run queued
  or in progress. No `ready` backlog item. pytest not run (no experiment this run).
- **Choice:** refill pass (protocol priority 4). Angle: daily uncertainty / financial-conditions indices (EPU, NFCI) as lagged
  next-day EUR/USD direction signals (free data, not yet considered).
- **Judgement call:** no item added; Bartsch 2019 is volatility-only, Christou et al. 2018 abstract lacks design details, Fossati-Lu
  2025 finds no directional signal for weekly NFCI. Recorded as refill note R119. Not a lead, not a pipeline failure; no notification.
- **Next run:** if still no `ready` item, refill again; the human-decision list (R105) remains the main unblocker.

## 2026-11-12 R120 (unattended)
- **State:** origin/main at 4c3aca2 (R119). Last research-batch run 43155068137 completed success and is recorded (E046). No run queued
  or in progress. No `ready` backlog item. pytest not run (no experiment this run).
- **Choice:** refill pass (protocol priority 4). Angle: COT net-position peaks/troughs (Tornell-Yuan 2012) as a lagged EUR/USD signal.
- **Judgement call:** no item added; only the abstract was verifiable (indicator definition and euro results unseen) and weekly COT
  extremes fall below the R090 power floor on dev. Recorded as refill note R120. Not a lead, not a pipeline failure; no notification.
- **Next run:** if still no `ready` item, refill again; the human-decision list (R105) remains the main unblocker.

## 2026-11-12 R121 (unattended)
- **State:** origin/main at e1d8c05 (R120). Last research-batch run 43155068137 completed success and is recorded (E046). No run queued
  or in progress. No `ready` backlog item. Local `main` was stale/diverged from origin; worked on a branch from origin/main and pushed
  to main. pytest not run (no experiment this run).
- **Choice:** refill pass (protocol priority 4). Angle: short-horizon (1-4 week) EUR/USD momentum/reversal and media-sentiment reversals.
- **Judgement call:** no item added; Filippou-Taylor-Wang 2021 needs news-sentiment data (added as item 6 to the R105 human list),
  Raza et al. weekly momentum already rejected in R085. Recorded as refill note R121. Not a lead, not a pipeline failure; no notification.
- **Next run:** if still no `ready` item, refill again; the human-decision list (R105) remains the main unblocker.

## 2026-11-12 R122 (unattended)
- **State:** origin/main at f804759 (R121). Last research-batch run 43155068137 completed success and is recorded (E046). No run queued
  or in progress. No `ready` backlog item. pytest not run (no experiment this run).
- **Choice:** refill pass (protocol priority 4). Angle: FX calendar anomalies (turn-of-month / turn-of-year / day-of-week) for EUR/USD.
- **Judgement call:** no item added; Kumar 2018 (already in library, R065) reports the anomalies disappeared in 2005-2014, the other hits
  are RON/USD or equity-only. Recorded as refill note R122. Not a lead, not a pipeline failure; no notification.
- **Next run:** if still no `ready` item, refill again; the human-decision list (R105) remains the main unblocker.

## 2026-11-12 R123 (unattended)
- **State:** origin/main at 005adb2 (R122). Last research-batch run 43155068137 completed success and is recorded (E046). No run queued
  or in progress. No `ready` backlog item. pytest not run (no experiment this run).
- **Choice:** refill pass (protocol priority 4). Angle: US Treasury auction days -> EUR/USD intraday direction.
- **Judgement call:** no item added; only news commentary and already-tested work (B40/B41, E039 NONE; KMW E022-E025, E032).
  Recorded as refill note R123. Not a lead, not a pipeline failure; no notification.
- **Next run:** if still no `ready` item, refill again; the human-decision list (R105) remains the main unblocker.

## 2026-11-12 R124 (unattended)
- **State:** origin/main at 7996343 (R123). Last research-batch run 43155068137 completed success and is recorded (E046). No run queued
  or in progress. No `ready` backlog item. Local `main` was stale/diverged; kept as local branch backup-stale-main, reset to origin/main.
  pytest not run (no experiment this run).
- **Choice:** refill pass (protocol priority 4). Angle: mechanically computed support/resistance (pivot points), not yet in the repo.
- **Judgement call:** added B56 (pivot R1/S1 first-touch continuation, dev, 1 trial, E045 rule, 120-min hold) and B57 (val, blocked).
  Basis is weak (Lund master's essay, EUR/USD win rates only, sample Jun-Dec 2017 inside dev) but verbatim-verified, mechanical, new
  family and adequately powered; the sign is fixed from the essay before any dev pivot statistic. Not a lead; no notification.
- **Next run:** pre-register B56 as E047.

## 2026-11-12 R125 (unattended)
- **State:** latest research-batch run 43155068137 (E046) completed success and was recorded in R111; none queued or in progress.
  Clone was on a detached HEAD with a stale shallow `main`; reset `main` to `origin/main` (9cdf038). pytest 393 passed.
  Top `ready` backlog item: B56.
- **Choice:** protocol step 3, pre-register B56 as E047 (only ready item; price data in repo, no download).
- **Action:** hypothesis/methodology/record.json written before any run; levels, touch, sign, hold and rule unchanged from the backlog
  draft (= E045 rule, 120-min hold). Two details fixed now, before data: a first-touch bar that also meets the other level's touch
  condition is skipped (counted), and the control is run at both +0.0023 and -0.0023 shifts. `pivot_touch.py`,
  `run_e047_pivot_touch.py`, 14 tests (incl. no look-ahead and random-walk no-edge). Synthetic smoke NONE (34 trades). batch.sh
  queues E047 (dev only). Backlog B56 `running`. Trials unchanged until it runs (dev 256, val 9, total 265).
- **Next run:** collect E047 when the research-batch run finishes.

## 2026-11-12 R126 (unattended)
- **State:** research-batch run 43291084015 (E047) completed success; outputs committed by github-actions[bot] (5ed400d), not yet
  recorded. No run queued or in progress. Clone was on a detached HEAD with a stale local `main`; reset `main` to `origin/main`.
  pytest 407 passed.
- **Choice:** collect E047 (protocol priority 1). Applied the pre-registered B56 rule exactly (R125): NONE (mean -0.187 < 1 pip,
  CI lower -1.588 < 0, t p 0.6078). No rule or threshold changed.
- **Judgement call:** thesis-window subset (+2.359) and London 16:00 cell (+2.782) are descriptive, post-hoc; not queued (lesson R076).
- **Action:** E047 recorded; B56 `done`, B57 closed unearned (0 trials). Trials dev 257, val 9, total 266. No lead, no notification.
- **Next run:** no `ready` item -> backlog refill (literature pass, 2-3 new items).

## 2026-11-12 R127 (unattended)
- **State:** origin/main at 23f66be (E047 recorded). Last research-batch run 43291084015 completed success and is recorded; none
  queued or in progress. Local `main` was stale/diverged (shallow clone); kept as branch backup-stale-main-r127, reset to origin/main.
  pytest not run (no experiment this run). No `ready` backlog item.
- **Choice:** refill pass (protocol priority 4). Angles: US-equity-close timing and lagged realized volatility -> direction.
- **Judgement call:** no item added; the only FX-direction source found (Breedon-Ranaldo via CXO) is the already-closed B14/E017 line.
  Adding a re-test would only inflate the trial count. 0 trials used. Not a lead; no notification.
- **Next run:** if still nothing `ready`, refill on an untried angle; the R105 human-decision data list still stands.

## 2026-11-12 R128 (unattended)
- **State:** origin/main at c64dc9c (R127 refill note). Last research-batch run 43291084015 completed success and is recorded (E047);
  none queued or in progress. No `ready` backlog item. pytest not run (no experiment this run).
- **Choice:** refill pass (protocol priority 4). Angle: PBoC daily CNY central-parity fixing (or fixing surprise) -> EUR/USD / USD direction.
- **Judgement call:** no item added. The one research source found (McCauley & Shu 2018, BIS WP 727) was readable only at landing-page
  level and studies fix determinants and EM co-movement with the RMB, not a G10/EUR/USD direction effect; a fixing-surprise test would
  also need USD/CNH data and sell-side fix expectations that the repo lacks. 0 trials used. Not a lead; no notification.
- **Next run:** if still nothing `ready`, refill on an untried angle; the R105 human-decision data list still stands.

## 2026-11-12 R129 (unattended)
- **State:** no `ready` backlog item; last research-batch run 43291084015 completed (success) and is recorded as E047; nothing queued.
- **Choice:** refill pass (protocol priority 4). Angles: (a) post-announcement drift after euro-area releases / ECB announcements in
  EUR/USD, (b) prior-day high/low breakout predictability in EUR/USD.
- **Judgement call:** no item added. The one relevant source opened (Valentin 2022, "The Post-ECB Announcement Drift", Goethe WP) is
  equities/rates only (Euro Stoxx, OIS, Bund), no FX; an EUR/USD transfer would need the ECB meeting calendar (unreachable, R106/R107)
  and sits below the R090 power floor (~48 dev meetings). Prior-day-level touches are the E045/E047 family (both NONE). 0 trials used.
  Not a lead; no notification.
- **Next run:** if still nothing `ready`, refill on an untried angle; the R105 human-decision data list still stands.

## 2026-11-13 R130 (unattended)
- **State:** no `ready` backlog item; last research-batch run 43291084015 completed (success) and is recorded as E047; nothing queued.
  pytest 407 passed.
- **Choice:** refill pass (protocol priority 4). Angles: (a) US equity-open / intraday equity -> EUR/USD spillover, (b) intraday
  mechanical technical rules in FX.
- **Judgement call:** no item added. Boehm & Kroner 2023 (Fed IFDP 1371) is an event study of US news on global assets, no FX forecasting
  rule; Neely & Weller 2003 (JIMF) find no excess returns to intraday technical rules after realistic costs; the NTNU high-frequency paper
  could not be opened. 0 trials used. Not a lead; no notification.
- **Next run:** if still nothing `ready`, refill on an untried angle; the R105 human-decision data list still stands.

## 2026-11-13 R135 (unattended)
- **State:** origin/main at e05f69b (R134). No `ready` backlog item; last research-batch run 43291084015 completed (success) and is
  recorded as E047; nothing queued or in progress.
- **Choice:** refill pass (protocol priority 4). Angle: month-of-year / Halloween seasonality in EUR/USD (untried in backlog; a
  whole-sample partition would clear the R090 power floor).
- **Judgement call:** no item added. Cellini & Cuccia (2014) report significant EUR/USD month effects but the readable abstract gives no
  months or signs; the "Sell in May" review covers stocks/commodities only. A pre-registered direction would have to come from dev data,
  i.e. a scan. 0 trials used. Not a lead; no notification.
- **Next run:** if still nothing `ready`, refill on an untried angle; the R105 human-decision data list still stands.

## 2026-11-13 R136 (unattended)
- **State:** origin/main at e4f1569 (R135). No `ready` backlog item; last research-batch run 43291084015 completed (success) and is
  recorded as E047; nothing queued or in progress. pytest 407 passed.
- **Choice:** refill pass (protocol priority 4). Angles: (a) FX option-expiry pinning at the 10:00 NY cut, (b) pre-/post-holiday
  effects in EUR/USD (both untried as items).
- **Judgement call:** no item added. (a) has no study and no downloadable historical expiry data; (b) Adelman 2017 reports a
  business-hours effect (already-tested Ranaldo family) and no holiday test; Ranaldo's holiday experiment is already logged and
  underpowered. 0 trials used. Not a lead; no notification.
- **Next run:** if still nothing `ready`, refill on an untried angle; the R105 human-decision data list still stands.

## 2026-11-13 R137 (unattended)
- **State:** origin/main at 4ee56a7 (R136). No `ready` backlog item; last research-batch run 43291084015 completed (success) and is
  recorded as E047; nothing queued or in progress.
- **Choice:** refill pass (protocol priority 4). Angle: CME FX futures expiry / IMM-date and roll effects on spot EUR/USD (untried).
- **Judgement call:** no item added. The only EUR/USD source (de Palacio 2016) is volatility-only and sign-neutral; the directional
  expiry evidence found is for EURO STOXX 50, not FX. 0 trials used. Not a lead; no notification.
- **Next run:** if still nothing `ready`, refill on an untried angle; the R105 human-decision data list still stands.

## 2026-11-13 R138 (unattended)
- **State:** origin/main at 8ea7cd9 (R137). No `ready` backlog item; last research-batch run 43291084015 completed (success) and is
  recorded as E047; nothing queued or in progress.
- **Choice:** refill pass (protocol priority 4). Angles: quarter-end USD funding (re-check), lagged US-DE 2y differential, post-BoE/SNB/ECB drift.
- **Judgement call:** no item added. Quarter-end already closed (swaps/basis only); yield-differential search gave only commentary;
  the policy-spillover papers opened are same-window event studies with no EUR/USD drift. 0 trials used. Not a lead; no notification.
- **Next run:** if still nothing `ready`, refill on an untried angle; the R105 human-decision data list still stands.

## 2026-11-13 R139 (unattended)
- **State:** origin/main at 3550dc3 (R138). No `ready` backlog item; last research-batch run 43291084015 completed (success) and is
  recorded as E047; nothing queued or in progress.
- **Choice:** refill pass (protocol priority 4). Angles: lunar cycle in FX, economic-surprise indices -> later EUR/USD returns.
- **Judgement call:** no item added. Lunar evidence is equity-only and null; the macro-news papers opened are same-window/impulse
  studies with no predictable EUR/USD drift, and surprise data is proprietary. 0 trials used. Not a lead; no notification.
- **Next run:** if still nothing `ready`, refill on an untried angle; the R105 human-decision data list still stands.

## 2026-11-13 R140 (unattended)
- **State:** origin/main at f683a76 (R139). No `ready` backlog item; last research-batch run 43291084015 completed (success) and is
  recorded as E047; nothing queued or in progress.
- **Choice:** refill pass (protocol priority 4). Angles: intraday cross-pair lead-lag into EUR/USD, Bollinger-band mean reversion.
- **Judgement call:** no item added. Cross-pair papers opened are contemporaneous order-flow or own-pair tick studies; the only lead
  claim (Maier-Paape-Platen 2015 preprint) is extrema timing on hourly candles, not a lagged-return result. Bollinger hits were vendor
  pages only. 0 trials used. Not a lead; no notification.
- **Next run:** if still nothing `ready`, refill on an untried angle; the R105 human-decision data list still stands.

## 2026-11-13 R141 (unattended)
- **State:** no `ready` backlog item; no research-batch run queued or in progress (last run 43291084015 recorded as E047).
- **Choice:** refill pass (protocol priority 4). Angles: weekly Fed H.4.1 release as a USD event; euro-area flash HICP -> later EUR/USD drift.
- **Judgement call:** no item added. Searches returned only data pages and news previews, no study with a direction. 0 trials used.
  Not a lead; no notification.
- **Next run:** if still nothing `ready`, refill on an untried angle; the R105 human-decision data list still stands.

## 2026-11-13 R142 (unattended)
- **State:** no `ready` backlog item; no research-batch run queued or in progress (last run 43291084015 recorded as E047).
- **Choice:** refill pass (protocol priority 4). Angles: daily candlestick (engulfing / inside-day) patterns; Fibonacci retracements in FX.
- **Judgement call:** no item added. Alanazi 2020 (EJF) claims engulfing-pattern profits for majors but only the abstract was
  readable (definition, horizon, EUR/USD result UNVERIFIED); Fibonacci source is a non-peer-reviewed bounce-frequency study with no
  trading result. 0 trials used. Not a lead; no notification.
- **Next run:** if still nothing `ready`, refill on an untried angle; the R105 human-decision data list still stands (add: Alanazi 2020 full text).

## 2026-11-13 R143 (unattended)
- **State:** no `ready` backlog item; no research-batch run queued or in progress (last run 43291084015 recorded as E047).
- **Choice:** refill pass (protocol priority 4). Angles: daily channel (Donchian) breakout rules on EUR/USD; Friday-afternoon / end-of-week position squaring.
- **Judgement call:** no item added. The only full-text source (Coakley et al. 2016 IRFA) finds channel breakout the weakest family and
  virtually no traditional rule significant in 2006-2015 (our dev period), with no data-snooping-robust EUR rule; Hsu-Taylor(-Wang) seen
  only via CXO summaries. End-of-week search found nothing new. 0 trials used. Not a lead; no notification.
- **Next run:** if still nothing `ready`, refill on an untried angle; the R105 human-decision data list still stands.

## 2026-11-13 R144 (unattended)
- **Choice:** refill pass (protocol priority 4; no `ready` item, no run queued, last run 43291084015 recorded as E047). Angles:
  lagged safe-haven channel (US equity fall -> later EUR/USD appreciation); intraday equity -> EUR/USD lead-lag.
- **Judgement call:** no item added. Ranaldo-Söderlind 2007 seen at abstract level only (PDF blocked, lag structure UNVERIFIED);
  Marsh-Miao 2012 tests the opposite direction with proprietary flow. 0 trials used. Not a lead; no notification.
- **Next run:** if still nothing `ready`, refill on an untried angle; the R105 human-decision data list still stands.

## 2026-11-13 R145 (unattended)
- **Choice:** refill pass (protocol priority 4; no `ready` item, no run queued, last run 43291084015 recorded as E047). Angles:
  euro-area flash PMI release drift; 17:00 NY rollover / end-of-day dealer-inventory effects.
- **Judgement call:** no item added. PMI search found news pages only; rollover search found only the already-tested KMW line and
  Boyarchenko-Larsen-Whelan (NY Fed SR 917), which is ES-futures-only. 0 trials used. Not a lead; no notification.
- **Next run:** if still nothing `ready`, refill on an untried angle; the R105 human-decision data list still stands.

## 2026-11-13 R146 (unattended)
- **Choice:** refill pass (protocol priority 4; no `ready` item, no run queued, last run 43291084015 recorded as E047). Angles:
  Google search volume / investor attention -> EUR/USD direction; FX option risk reversals -> EUR/USD direction.
- **Judgement call:** no item added. Attention literature read is volatility-only or abstract-level, and Han-Wu-Yin 2018 states no
  predictability for developed-market currencies; risk reversals have no verified basis and no runner-downloadable data. 0 trials.
  Not a lead; no notification.
- **Next run:** if still nothing `ready`, refill on an untried angle; the R105 human-decision data list still stands.

## 2026-11-13 R147 (unattended)
- **Choice:** refill pass (protocol priority 4; no `ready` item, no run queued, last run 43291084015 recorded as E047). Angles:
  US corporate tax dates / mid-quarter reserve drains -> EUR/USD spot direction; Asian-session range breakout at the London open.
- **Judgement call:** no item added. The two papers opened (ECB WP 3017, Boston Fed WP 18-6) concern the basis and forward premia,
  not spot direction; the Asian-range breakout family was already rejected in E004. 0 trials used. Not a lead; no notification.
- **Next run:** if still nothing `ready`, refill on an untried angle; the R105 human-decision data list still stands.

## 2026-11-13 R148 (unattended)
- **Choice:** refill pass (protocol priority 4; no `ready` item, no run queued, last run 43291084015 recorded as E047). Angles:
  delayed EUR/USD drift after US CPI releases; EUR/USD direction on US-only holidays.
- **Judgement call:** no item added. Bank of Canada SAN 2025-10 measures only the immediate 20-25 min reaction (CAD/USD); the holiday
  angle returned only vendor pages and already-logged sources. 0 trials used. Not a lead; no notification.
- **Next run:** if still nothing `ready`, refill on an untried angle; the R105 human-decision data list still stands.

## 2026-11-13 R149 (unattended)
- **Choice:** refill pass (protocol priority 4; no `ready` item, no run queued, last run 43291084015 recorded as E047). Angles:
  cross-border dividend payment flows -> EUR/USD; Japanese fiscal-year-end repatriation -> EUR/USD.
- **Judgement call:** no item added. Zheng 2023 (UChicago JMP) gives a verified direction (paying currency depreciates after
  large payment dates) but needs a commercial dividend calendar and the pooled effect (~4.7 bp at t+2) is below the 1-pip bar /
  SPEC 4 costs; the Japanese angle returned only news pages. 0 trials used. Not a lead; no notification.
- **Next run:** if still nothing `ready`, refill on an untried angle; the R105 human-decision data list still stands (a euro-area
  dividend payment calendar would be the only route to test Zheng 2023 on EUR/USD).

## 2026-11-13 R150 (unattended)
- **Choice:** refill pass (protocol priority 4; no `ready` item, no run queued, last run 43291084015 recorded as E047). Angles:
  weekly US initial jobless claims -> later EUR/USD drift; Fed Beige Book release -> EUR/USD direction.
- **Judgement call:** no item added. Claims angle returned only news/broker pages; Zavodny-Ginther 2005 covers US rates and
  equities same-day only (no FX, no drift). 0 trials used. Not a lead; no notification.
- **Housekeeping note:** the local clone's `main` had diverged from origin/main (origin history differs; local stale commits
  E035/E036/R079 are not on origin by hash). Local `main` was left untouched (no destructive reset); this run worked on a branch
  tracking origin/main and pushed to origin main.
- **Next run:** if still nothing `ready`, refill on an untried angle; the R105 human-decision data list still stands. 30+
  consecutive refill passes with no item added suggest the free-data, verified-basis idea pool is close to exhausted.

## 2026-11-13 R151 (unattended)
- **Choice:** refill pass (protocol priority 4; no `ready` item, no run queued, last run 43291084015 recorded as E047). Angles:
  Asian equity overnight return -> European-session EUR/USD; bid-ask spread / liquidity shocks -> later EUR/USD direction.
- **Judgement call:** no item added. (a) only already-logged sources and news pages; (b) Evans 2020 is cross-sectional/monthly with
  EUR/USD contemporaneous only, Osler et al. trade-level, BIS WP 1229 abstract only. 0 trials used. Not a lead; no notification.
- **Housekeeping note:** local `main` had diverged (stale E035/E036/R079 commits); it was saved as local branch
  `stale-local-main` and `main` reset to origin/main before work. Nothing on origin changed.
- **Next run:** if still nothing `ready`, refill on an untried angle; the R105 human-decision data list still stands.

## 2026-11-13 R152 (unattended)
- **Choice:** refill pass (protocol priority 4; no `ready` item, no run queued, last run 43291084015 recorded as E047). Angles:
  German ZEW / Ifo sentiment releases -> post-release EUR/USD drift; euro-area sovereign bond auction days -> EUR/USD.
- **Judgement call:** no item added. (a) the two academic PDFs found could not be opened (permission timeout, bot challenge; not
  circumvented), so nothing is recorded from them; (b) Beetsma et al. 2018 JMCB is yields-only. 0 trials used. Not a lead; no notification.
- **Housekeeping:** worked on a detached checkout of origin/main (local `main` still holds the stale pre-R080 commits); pushed to origin main.
- **Next run:** if still nothing `ready`, refill on an untried angle; the R105 human-decision data list still stands.

## 2026-11-13 R153 (interactive, human-directed)
- **Human request:** pivot to (1) a 1-hour breakout of a set resistance level with entry on a lower timeframe, and (2) a
  multi-timeframe alignment strategy (1h, 30m, 15m agree -> trade 5m/10m). Asked for definitions; human answered "what do you
  recommend" / "not sure", so the agent fixed them before any data was seen.
- **Choice:** added B58 (1h 24-bar swing-high/low breakout, 5m break-and-retest entry, 60-min hold) and B59 (EMA20 state on
  1h/30m/15m, 5m EMA20 cross trigger, 60-min hold), each with a blocked val confirmation. Both use the E045/E047 decision rule
  unchanged. Ranked as the only `ready` items, B58 first (human named it first). Practitioner basis only (no published EUR/USD
  evidence); prior stated as low. 0 trials until they run (each +1 dev). Scheduled runs will pre-register and run them in order.

## 2026-11-13 R154 (unattended)
- **State:** latest research-batch run 43291084015 (E047) completed success and is recorded (R126); none queued or in progress.
  Worked on a detached checkout of origin/main (d9a528b; local `main` still holds stale pre-R080 commits, untouched). pytest 407
  passed before changes. Top `ready` backlog item: B58 (human-directed, R153).
- **Choice:** protocol step 3, pre-register B58 as E048 (price data in repo, no download).
- **Action:** hypothesis/methodology/record.json written before any run; level, breakout window, retest, hold and rule unchanged from
  the backlog draft (= E045/E047 rule, 60-min hold). Details fixed now, before data: "previous 24 bars" = 24 clock hours with >= 20
  valid; first long/first short setup per FX trading date (17:00 NY roll); a 5m bar that dips within 1 pip but closes through L
  cancels; retest signal stamped bucket start + 4 min (fill at the 5m close). `breakout_retest.py`, `run_e048_breakout_retest.py`,
  14 tests (incl. no look-ahead by truncation and random-walk no-edge). Synthetic smoke NONE (14 trades). batch.sh queues E048
  (dev only). Backlog B58 `running`. Trials unchanged until it runs (dev 257, val 9, total 266).
- **Next run:** collect E048 when the research-batch run finishes; then B59.

## 2026-11-14 R155 (unattended)
- **State:** research-batch run 43528337777 (E048) completed success; outputs committed by github-actions[bot] (c3259d5), not yet
  recorded. No run queued or in progress. Clone was on a detached HEAD; reset local `main` to `origin/main` (the stale pre-R080 local
  commits were never on origin and are superseded there). pytest 421 passed.
- **Choice:** collect E048 (protocol priority 1). Applied the pre-registered B58 rule exactly (R154): NONE (mean -0.744 < 1 pip,
  CI lower -2.614 < 0, t p 0.7897). No rule or threshold changed.
- **Judgement call:** the long leg (+0.594) and the no-retest breakout-close entry (+0.312) are descriptive and below 1 pip; not queued
  (lesson R076).
- **Action:** E048 recorded; B58 `done`, B58v closed unearned (0 trials). Trials dev 258, val 9, total 267. No lead, no notification.
- **Next run:** top `ready` item B59 (multi-timeframe alignment, human-directed) -> pre-register as E049.

## 2026-11-14 R156 (unattended)
- **State:** last research-batch run 43528337777 (E048) completed and recorded in R155; nothing queued or in progress. Local clone
  was a stale shallow `main`; work done on a branch checked out from `origin/main` (994ea0c) and pushed to `main`. pytest 421 passed
  before changes.
- **Choice:** top `ready` backlog item B59 (human-directed multi-timeframe alignment; protocol priority 3). No other ready item.
- **Action:** hypothesis/methodology/record.json written before any run; state, trigger, window, hold and rule unchanged from the
  backlog draft (= E048 rule). Details fixed now, before data: a bar exists with >= 1 minute in its UTC bucket; EMA20 =
  ewm(span 20, adjust=False, min_periods 20) over existing bars; higher-timeframe state from the bucket ending exactly at floor(T, m)
  (missing -> NONE); previous 5m bucket must be contiguous for a cross; no per-day cap (non-overlap only). `mtf_alignment.py`,
  `run_e049_mtf_alignment.py`, 13 tests (incl. state invariance to data at/after T, no look-ahead by truncation, random-walk no-edge).
  Synthetic smoke NONE (145 trades). batch.sh queues E049 (dev only). Backlog B59 `running`. Trials unchanged until it runs (dev 258,
  val 9, total 267).
- **Next run:** collect E049 when the research-batch run finishes.

## 2026-11-14 R157 (unattended)
- **State:** research-batch run 43541310326 (E049) completed success; outputs committed by github-actions[bot] (577da62), not yet
  recorded. No run queued or in progress. Local `main` was a stale shallow clone; unshallowed and fast-forwarded to `origin/main`.
  pytest 434 passed.
- **Choice:** collect E049 (protocol priority 1). Applied the pre-registered B59 rule exactly (R156): NONE (mean +0.216 < 1 pip,
  CI lower -0.156 < 0, t p 0.1469; not WEAK since neither CI lower > 0 nor p < 0.05). No rule or threshold changed.
- **Judgement call:** the short leg (+0.373, p 0.0938) and the alignment-minus-control lift (about +0.5 pips) are descriptive and below
  1 pip; not queued (lesson R076).
- **Action:** E049 recorded; B59 `done`, B59v closed unearned (0 trials). Trials dev 259, val 9, total 268. No lead, no notification.
- **Next run:** no `ready` item remains -> backlog refill (protocol priority 4).

## 2026-11-14 R158 (unattended)
- **State:** last research-batch run 43541310326 completed and recorded (E049). No run queued or in progress. No `ready` backlog item.
  Local `main` had diverged from `origin/main` (stale clone); kept as `backup-stale-main` locally and reset `main` to `origin/main`.
  pytest 434 passed.
- **Choice:** refill (protocol priority 4). Three new angles (retail positioning, cross-border payment-date flows) plus a DST
  re-check; no verified, adequately powered EUR/USD basis found -> no item added (refill note R158). No lead, no notification.
- **Next run:** backlog still has no `ready` item -> another refill unless the human adds items (R105 data-needs list unchanged).

## 2026-11-14 R160 (unattended)
- **State:** last research-batch run 43541310326 completed and recorded (E049). No run queued or in progress. No `ready` backlog item.
  Worked from `origin/main` (local `main` stale/diverged, not used). pytest 434 passed.
- **Choice:** refill (protocol priority 4): copper -> EUR/USD and Bund futures -> EUR/USD lead-lag. No verified, adequately powered
  EUR/USD direction basis -> no item added (refill note R160). No lead, no notification.
- **Next run:** another refill unless the human adds items (R105 data-needs list unchanged).

## 2026-11-14 R161 (unattended)
- **State:** last research-batch run 43541310326 completed and recorded (E049). No run queued or in progress. No `ready` backlog item.
  Worked from `origin/main` (local `main` stale, shallow history, not used). pytest 434 passed.
- **Choice:** refill (protocol priority 4): ECB exchange-rate communication (no "speech"/"Lagarde" entry in research/ before this run) and
  option-implied volatility as an EUR/USD direction predictor (no "implied vol" entry). No verified, adequately powered EUR/USD
  direction basis -> no item added (refill note R161). No lead, no notification.
- **Next run:** another refill unless the human adds items (R105 data-needs list unchanged).

## 2026-11-14 R162 (unattended)
- **State:** no research-batch run queued or in progress; last run 43541310326 already recorded (E049); no `ready` backlog item.
- **Decision:** refill pass (AUTONOMOUS_PROTOCOL step 4) on angles not yet in research/: session-VWAP deviation mean reversion (the
  never-tested S004 candidate) and intraday time-series momentum in FX. No verified EUR/USD direction basis -> no item added (refill
  note R162). No lead, no notification.
- **Next run:** another refill unless the human adds items (R105 data-needs list unchanged).

## 2026-11-14 R163 (unattended)
- **State:** no research-batch run queued or in progress; last run 43541310326 already recorded (E049); no `ready` backlog item.
  Local clone had stale divergent history; reset to origin/main before work (no local-only work lost; tree was clean).
- **Decision:** refill pass (AUTONOMOUS_PROTOCOL step 4) on lagged BTP-Bund spread -> EUR/USD and ECB accounts / information shocks
  -> EUR/USD drift. No verified tradable EUR/USD direction basis -> no item added (refill note R163). No lead, no notification.
- **Next run:** another refill unless the human adds items (R105 data-needs list unchanged).

## 2026-11-14 R164 (unattended)
- **State:** no research-batch run queued or in progress; last run 43541310326 already recorded (E049); no `ready` backlog item.
  Local clone was stale/diverged; reset to origin/main (tree clean, no local-only work).
- **Decision:** refill pass (AUTONOMOUS_PROTOCOL step 4) on FX option-expiry pinning (10:00 NY cut) and geopolitical-risk index ->
  EUR/USD. No verified EUR/USD direction basis or data -> no item added (refill note R164). No lead, no notification.
- **Next run:** another refill unless the human adds items (R105 data-needs list unchanged).

## 2026-11-14 R166 (unattended)
- **State:** no research-batch run queued or in progress; last run 43541310326 already recorded (E049); no `ready` backlog item.
  Local clone was stale/diverged; kept as branch backup-stale-main-20261114 locally (not pushed) and reset to origin/main.
- **Decision:** refill pass (AUTONOMOUS_PROTOCOL step 4) on GDELT news tone -> next-day EUR/USD and ECB speeches -> EUR/USD drift.
  No pre-registrable verified basis or runner-feasible data -> no item added (refill note R166). No lead, no notification.
- **Next run:** another refill unless the human adds items (R105 data-needs list unchanged).

## 2026-11-14 R168 (unattended)
- **State:** no research-batch run queued or in progress; last run 43541310326 already recorded (E049); no `ready` backlog item.
  Local clone was stale/diverged; kept as local branch backup-local-main-20261114 (not pushed) and reset to origin/main.
- **Decision:** refill pass (AUTONOMOUS_PROTOCOL step 4) on yen-intervention spillover and bitcoin weekend returns -> EUR/USD.
  No pre-registrable verified basis -> no item added (refill note R168). No lead, no notification.
- **Next run:** another refill unless the human adds items (R105 data-needs list unchanged).

## 2026-11-14 R169 (unattended)
- **State:** no research-batch run queued or in progress; last run 43541310326 already recorded (E049); no `ready` backlog item.
  Local clone was stale/diverged; kept as local branch backup-old-main (not pushed) and reset to origin/main.
- **Decision:** refill pass (AUTONOMOUS_PROTOCOL step 4) on euro-area sovereign rating announcements and ECB TLTRO repayment dates ->
  EUR/USD. Published evidence is null for direction (volatility only) -> no item added (refill note R169). No lead, no notification.
- **Next run:** another refill unless the human adds items (R105 data-needs list unchanged).

## 2026-11-14 R170 (unattended)
- **State:** no research-batch run queued or in progress; last run 43541310326 already recorded (E049); no `ready` backlog item.
  Local main was stale/diverged; left untouched, work done on local branch run-r170 from origin/main and pushed to main.
- **Decision:** refill pass (AUTONOMOUS_PROTOCOL step 4) on index/portfolio rebalancing flows and TGA swings -> EUR/USD.
  No new verified, pre-registrable basis -> no item added (refill note R170). No lead, no notification.
- **Next run:** another refill unless the human adds items (R105 data-needs list unchanged). Refill yield has been zero for R158-R170;
  the human may want to add items or redirect the line.

## 2026-11-14 R171 (unattended)
- **State:** no research-batch run queued or in progress (last run 43541310326 completed, recorded as E049); no `ready` backlog item.
  Local main was stale/diverged; left untouched, work done on a local branch from origin/main and pushed to main.
- **Decision:** refill pass (AUTONOMOUS_PROTOCOL step 4) on lagged US Treasury yield changes and Taylor-rule fundamentals -> EUR/USD.
  No new verified, pre-registrable basis -> no item added (refill note R171). No lead, no notification.
- **Next run:** another refill unless the human adds items. Refill yield has been zero for R158-R171; the human may want to add items
  or redirect the line.

## 2026-11-14 R172 (unattended)
- **State:** no research-batch run queued or in progress (last run 43541310326 completed, recorded as E049); no `ready` backlog item.
- **Decision:** refill pass (AUTONOMOUS_PROTOCOL step 4) on Hurst-exponent / intraday anti-persistence regimes and Christmas/holiday-season
  low-liquidity drift -> EUR/USD. No new verified, pre-registrable basis -> no item added (refill note R172). No lead, no notification.
- **Next run:** another refill unless the human adds items. Refill yield has been zero for R158-R172.

## 2026-11-14 R173 (unattended)
- **State:** no research-batch run queued or in progress (last run 43541310326 completed, recorded as E049); no `ready` backlog item.
- **Decision:** refill pass (AUTONOMOUS_PROTOCOL step 4) on EIA weekly crude-inventory releases and the Jackson Hole symposium -> EUR/USD.
  No new verified, pre-registrable basis -> no item added (refill note R173). No lead, no notification.
- **Next run:** another refill unless the human adds items. Refill yield has been zero for R158-R173.

## 2026-11-14 R174 (unattended)
- **State:** no research-batch run queued or in progress (last run 43541310326 completed, recorded as E049); no `ready` backlog item.
- **Decision:** refill pass (AUTONOMOUS_PROTOCOL step 4) on weekly time-series return reversal and NR7/inside-day range contraction ->
  EUR/USD. No new verified, pre-registrable basis -> no item added (refill note R174). No lead, no notification.
- **Next run:** another refill unless the human adds items. Refill yield has been zero for R158-R174.

## 2026-11-14 R175 (unattended)
- **State:** no research-batch run queued or in progress (last run 43541310326 completed, recorded as E049); no `ready` backlog item.
- **Decision:** refill pass (AUTONOMOUS_PROTOCOL step 4) on FOMC blackout period and US Treasury coupon payment dates -> EUR/USD.
  No new verified, pre-registrable basis -> no item added (refill note R175). No lead, no notification.
- **Next run:** another refill unless the human adds items. Refill yield has been zero for R158-R175.

## 2026-11-14 R176 (unattended)
- **State:** no research-batch run queued or in progress (last run 43541310326 completed, recorded as E049); no `ready` backlog item.
- **Decision:** refill pass (AUTONOMOUS_PROTOCOL step 4) on Friday/pre-weekend intraday EUR/USD pattern and illiquidity shocks ->
  EUR/USD. No new verified, pre-registrable basis -> no item added (refill note R176). No lead, no notification.
- **Next run:** another refill unless the human adds items. Refill yield has been zero for R158-R176.

## 2026-11-14 R178 (unattended)
- **State:** no research-batch run queued or in progress (last run 43541310326 completed, recorded as E049); no `ready` backlog item.
- **Decision:** refill pass (AUTONOMOUS_PROTOCOL step 4) on Asian holidays (Chinese New Year / Golden Week) and Bank of Japan policy
  announcements -> EUR/USD. No new verified, pre-registrable basis -> no item added (refill note R178). No lead, no notification.
- **Next run:** another refill unless the human adds items. Refill yield has been zero for R158-R178.

## 2026-11-15 R180 (unattended)
- **State:** no research-batch run queued or in progress (last run 43541310326 completed, recorded as E049); no `ready` backlog item.
- **Decision:** refill pass (AUTONOMOUS_PROTOCOL step 4) on volatility (realized / risk premium) -> EUR/USD direction and CME
  quarterly futures roll (IMM dates) -> spot. No new verified, pre-registrable basis -> no item added (refill note R180). No lead, no notification.
- **Next run:** another refill unless the human adds items. Refill yield has been zero for R158-R180.

## 2026-11-15 R181 (unattended)
- **State:** no research-batch run queued or in progress (last run 43541310326 completed, recorded as E049); no `ready` backlog item.
- **Decision:** refill pass (AUTONOMOUS_PROTOCOL step 4) on US PCE release drift and ECB reserve maintenance period / liquidity ->
  EUR/USD. No new verified, pre-registrable basis -> no item added (refill note R181). No lead, no notification.
- **Next run:** another refill unless the human adds items. Refill yield has been zero for R158-R181.

## 2026-11-15 R182 (unattended)
- **State:** no research-batch run queued or in progress (last run 43541310326 completed, recorded as E049); no `ready` backlog item.
- **Decision:** refill pass (AUTONOMOUS_PROTOCOL step 4) on quote-volume imbalance and short-horizon intraday reversal in EUR/USD.
  Two papers opened (ES futures overnight drift; US-stock autocorrelation term structure), neither on FX -> no item added (refill note
  R182). No lead, no notification.
- **Next run:** another refill unless the human adds items. Refill yield has been zero for R158-R182; the angle space reachable with
  verified free sources and the repo's data looks largely exhausted, so a human-added backlog item or data source (e.g. B12 release
  dates) would be the most useful input.

## 2026-11-15 R183 (unattended)
- **State:** no research-batch run queued or in progress (last run 43541310326 completed, recorded as E049); no `ready` backlog item.
- **Decision:** refill pass (AUTONOMOUS_PROTOCOL step 4) on Sentix investor confidence release and euro-area flash GDP release ->
  EUR/USD drift. Only broker/news pages, no study -> no item added (refill note R183). No lead, no notification.
- **Next run:** another refill unless the human adds items. Refill yield has been zero for R158-R183; a human-added backlog item or
  data source (e.g. a historical release calendar for B6/B12) remains the most useful input.

## 2026-11-15 R184 (unattended)
- **State:** no research-batch run queued or in progress (last run 43541310326 completed, recorded as E049); no `ready` backlog item.
- **Decision:** refill pass (AUTONOMOUS_PROTOCOL step 4) on US ISM manufacturing PMI release -> EUR/USD drift and intraday RSI mean
  reversion in EUR/USD. ISM: news pages only. RSI: Frömmel-Lampaert 2016 FRL opened (RUB/USD only, costs wipe out profits) -> no item
  added (refill note R184). No lead, no notification.
- **Next run:** another refill unless the human adds items. Refill yield has been zero for R158-R184; a human-added backlog item or
  data source (e.g. a historical release calendar for B6/B12) remains the most useful input.

## 2026-11-15 R185 (unattended)
- **State:** no research-batch run queued or in progress (last run 43541310326 completed, recorded as E049); no `ready` backlog item.
- **Decision:** refill pass (AUTONOMOUS_PROTOCOL step 4) on ECB monetary policy accounts release -> EUR/USD drift and lunar cycle ->
  EUR/USD. Accounts: news pages plus one Aalto bachelor's thesis abstract (contemporaneous decision-window reaction, OIS shocks). Lunar:
  Herbst 2007 (DJIA, null) -> no item added (refill note R185). No lead, no notification.
- **Next run:** another refill unless the human adds items. Refill yield has been zero for R158-R185; a human-added backlog item or
  data source (e.g. a historical release calendar for B6/B12) remains the most useful input.

## 2026-11-15 R186 (unattended)
- **State:** no research-batch run queued or in progress (last run 43541310326 completed, recorded as E049); no `ready` backlog item.
- **Decision:** refill pass (AUTONOMOUS_PROTOCOL step 4) on FOMC press-conference reversal of the statement-window EUR/USD move and
  lagged gold -> next-day EUR/USD. Press conference: Acosta et al. FRBSF WP 2025-30 (rate-surprise correlation -0.14, no FX reversal
  test; below R090 power floor). Gold: Apergis 2014 IREF (AUD/USD only) -> no item added (refill note R186). No lead, no notification.
- **Next run:** another refill unless the human adds items. Refill yield has been zero for R158-R186; a human-added backlog item or
  data source (e.g. a historical release calendar for B6/B12) remains the most useful input.

## 2026-11-15 R187 (unattended)
- **State:** last research-batch run 43541310326 (E049) completed and recorded; no run queued or in progress; no `ready` backlog item.
  Workspace local `main` had diverged (stale history, 50 commits); reset to origin/main, old tip kept on local branch
  `stale-local-main-backup` (not pushed).
- **Decision:** refill pass (AUTONOMOUS_PROTOCOL step 4) on US equity close / equity-fund demand -> EUR/USD and Bitcoin -> EUR/USD.
  Rey et al. 2024 (contemporaneous, proprietary holdings) and Eross et al. 2019 (Bitcoin only) -> no item added (refill note R187).
  No lead, no notification.
- **Next run:** another refill unless the human adds items. Refill yield has been zero for R158-R187.

## 2026-11-15 R188 (unattended)
- **State:** last research-batch run 43541310326 (E049) completed and recorded; no run queued or in progress; no `ready` backlog item.
  Workspace local `main` again diverged (stale history); reset to origin/main (no push of stale commits).
- **Decision:** refill pass (AUTONOMOUS_PROTOCOL step 4) on pre-release drift before US macro news -> EUR/USD and Fed speeches ->
  post-speech EUR/USD drift. Kurov et al. 2017 appendix (equity/bond futures, drift signed by realized surprise), Ayadi et al. 2023,
  Sekkel-Zhang-Stern 2025 (CAD/USD), Djourelova et al. 2025 (no FX) -> no item added (refill note R188). No lead, no notification.
- **Next run:** another refill unless the human adds items. Refill yield has been zero for R158-R188.

## 2026-11-15 R189 (unattended)
- **State:** last research-batch run 43541310326 (E049) completed and recorded; no run queued or in progress; no `ready` backlog item.
  Workspace local `main` again diverged (stale history); backed up to a local branch and reset to origin/main (no push of stale commits).
- **Decision:** refill pass (AUTONOMOUS_PROTOCOL step 4) on head-and-shoulders pattern -> EUR/USD and intraday volatility-breakout /
  opening-range rules on FX. Osler-Chang 1995 (abstract only, PDF not openable), Zarattini et al. 2024 (US stocks), Vaughters 2018 and
  Sokolovski 2011 (EUR/USD technical rules, net-negative after costs) -> no item added (refill note R189). No lead, no notification.
- **Next run:** another refill unless the human adds items. Refill yield has been zero for R158-R189.

## 2026-11-15 R190 (unattended)
- **State:** last research-batch run 43541310326 (E049) completed and recorded; no run queued or in progress; no `ready` backlog item.
  Workspace local `main` again diverged (stale history); worked on a detached checkout of origin/main (no push of stale commits).
- **Decision:** refill pass (AUTONOMOUS_PROTOCOL step 4) on Ramadan / Hijri-calendar effect -> EUR/USD and Japanese fiscal-year-end
  repatriation -> EUR/USD. Ozkan 2019 JIABR (Turkish Dollar/Euro markets, abstract only), Halari et al. 2018 (equities), Lopez-Martin
  2022 (crypto); (b) broker/news pages only -> no item added (refill note R190). No lead, no notification.
- **Next run:** another refill unless the human adds items. Refill yield has been zero for R158-R190.

## 2026-11-15 R191 (unattended)
- **State:** last research-batch run 43541310326 (E049) completed and recorded; no run queued or in progress; no `ready` backlog item.
  Workspace local `main` again diverged (stale history); reset to origin/main (no push of stale commits).
- **Decision:** refill pass (AUTONOMOUS_PROTOCOL step 4) on single-centre public holidays -> EUR/USD and the FX pre-holiday effect.
  Ranaldo 2007 (holiday section already logged), Howarth 2008 (EM pairs, no holiday test), Aydogan-Booth 2003 (Turkish, UNVERIFIED)
  -> no item added (refill note R191). No lead, no notification.
- **Next run:** another refill unless the human adds items. Refill yield has been zero for R158-R191.

## 2026-11-15 R192 (unattended)
- **State:** last research-batch run 43541310326 (E049) completed and recorded; no run queued or in progress; no `ready` backlog item.
  Workspace local `main` again diverged (stale history); kept as local branch `stale-local-main-backup`, main reset to origin/main
  (no push of stale commits). pytest 434 passed.
- **Decision:** refill pass (AUTONOMOUS_PROTOCOL step 4) on German Ifo / ZEW survey releases -> EUR/USD post-release drift and
  Bank of England MPC announcements -> EUR/USD spillover. Volta-Aste 2022 (equity indices only, transfer entropy, no FX); ZEW DP 09-010
  not openable (UNVERIFIED) -> no item added (refill note R192). No lead, no notification.
- **Next run:** another refill unless the human adds items. Refill yield has been zero for R158-R192.

## 2026-11-15 R193 (unattended)
- **State:** last research-batch run 43541310326 (E049) completed and recorded; no run queued or in progress; no `ready` backlog item.
  Workspace local `main` had diverged again (stale history); kept as local branch `backup-stale-main`, main reset to origin/main
  (no push of stale commits). pytest 434 passed.
- **Decision:** refill pass (AUTONOMOUS_PROTOCOL step 4) on US Treasury auction results -> EUR/USD and December / turn-of-year USD
  seasonality. Krohn (FRBSF) already logged R085; December hits are broker/vendor pages only -> no item added (refill note R193).
  No lead, no notification.
- **Next run:** another refill unless the human adds items. Refill yield has been zero for R158-R193; the price-only literature
  appears exhausted and a human decision (new data source, e.g. an economic calendar for B6, or OOS use for B7) would unblock work.

## 2026-11-15 R194 (unattended)
- **Decision:** refill pass (AUTONOMOUS_PROTOCOL step 4): no ready backlog item, no research-batch run queued or unrecorded
  (latest 43541310326 = E049). Angles not yet in research/: Italian BTP-Bund spread -> next-day EUR/USD and cross-border M&A ->
  EUR/USD. Only news pages for (a); (b) needs licensed monthly deal data / single event -> no item added (refill note R194).
  No lead, no notification.
- **Next run:** another refill unless the human adds items. Refill yield has been zero for R158-R194; a human decision (new data
  source, e.g. an economic calendar for B6, or OOS use for B7) would unblock work.

## 2026-11-15 R195 (unattended)
- **Decision:** refill pass (AUTONOMOUS_PROTOCOL step 4): no ready backlog item, no research-batch run queued or unrecorded
  (latest 43541310326 = E049). Angles not yet in research/: Swiss franc / EUR/CHF lead-lag -> EUR/USD and US inflation /
  breakevens -> EUR/USD. Only broker pages for (a); (b) BIS WP 1320 landing page only, monthly realised-inflation predictor below the
  power floor -> no item added (refill note R195). No lead, no notification.
- **Next run:** another refill unless the human adds items. Refill yield has been zero for R158-R195; a human decision (new data
  source, e.g. an economic calendar for B6, or OOS use for B7) would unblock work.

## 2026-11-15 R196 (unattended)
- **Decision:** refill pass (AUTONOMOUS_PROTOCOL step 4): no ready backlog item, no research-batch run queued or unrecorded
  (latest 43541310326 = E049). Angles not yet in research/: Fed liquidity (reserves/RRP/TGA) -> EUR/USD and ECB weekly financial
  statement -> EUR/USD. (a) IFDP 1289 is a same-day funding-spread study, no FX forecast; (b) no study -> no item added (refill note
  R196). No lead, no notification.
- **Next run:** another refill unless the human adds items. Refill yield has been zero for R158-R196; a human decision (new data
  source, e.g. an economic calendar for B6, or OOS use for B7) would unblock work.

## 2026-11-15 R197 (unattended)
- **Decision:** refill pass (AUTONOMOUS_PROTOCOL step 4): no ready backlog item, no research-batch run queued or unrecorded
  (latest 43541310326 = E049). Angles not yet in research/: Ichimoku cloud and MACD crossover rules -> EUR/USD. Both sources found
  report no stable/out-of-sample FX profitability (Deng et al. 2021 IJFE; Franco Silva 2012 thesis) -> no item added (refill note
  R197). No lead, no notification.
- **Next run:** another refill unless the human adds items. Refill yield has been zero for R158-R197; a human decision (new data
  source, e.g. an economic calendar for B6, or OOS use for B7) would unblock work.

## 2026-11-15 R198 (unattended)
- **Decision:** refill pass (AUTONOMOUS_PROTOCOL step 4): no ready backlog item, no research-batch run queued or unrecorded
  (latest 43541310326 = E049). Angles not yet in research/: Google Trends attention and volume profile / extreme trading imbalance
  -> EUR/USD. Sources found are monthly (Bulut 2018), volatility-only (Goddard-Kita-Wang) or need signed futures order flow on a
  1999-2005 sample (Chen-Kao EFMA 2009) -> no item added (refill note R198). No lead, no notification.
- **Next run:** another refill unless the human adds items. Refill yield has been zero for R158-R198; a human decision (new data
  source, e.g. an economic calendar for B6, or OOS use for B7) would unblock work.

## 2026-11-15 R199 (unattended)
- **Decision:** refill pass (AUTONOMOUS_PROTOCOL step 4): no ready backlog item, no research-batch run queued or unrecorded
  (latest 43541310326 = E049). Angles not yet in research/: variance-ratio / autocorrelation inefficiency and Kalman-filter trend
  -> EUR/USD. Sources found give no sign/horizon (Bošnjak et al. 2025, daily, efficiency conclusion) or are in-sample equity-only
  (Benhamou, E-mini S&P) -> no item added (refill note R199). No lead, no notification.
- **Next run:** another refill unless the human adds items. Refill yield has been zero for R158-R199; a human decision (new data
  source, e.g. an economic calendar for B6, or OOS use for B7) would unblock work.

## 2026-11-15 R200 (unattended)
- **Decision:** refill pass (AUTONOMOUS_PROTOCOL step 4): no ready backlog item, no research-batch run queued or unrecorded
  (latest 43541310326 = E049). Angles not yet in research/: London lunch-hour pattern, PPP/valuation deviation and hourly
  short-term reversal -> EUR/USD. Only relevant sources found are already logged (Breedon-Ranaldo home-hours, closed by E017;
  Wiśniewska 2014) or monthly -> no item added (refill note R200). No lead, no notification.
- **Next run:** another refill unless the human adds items. Refill yield has been zero for R158-R200; a human decision (new data
  source, e.g. an economic calendar for B6, or OOS use for B7) would unblock work.

## 2026-11-15 R201 (unattended)
- **Decision:** refill pass (AUTONOMOUS_PROTOCOL step 4): no ready backlog item, no research-batch run queued or unrecorded
  (latest 43541310326 = E049). Angles not yet in research/: euro-area sovereign CDS / credit risk and US trade-balance releases
  -> EUR/USD. Della Corte-Jeanneret-Patelli (JFE 2023) gives a signed weekly+ USD/EUR predictor but needs licensed IHS Markit
  quanto-CDS data and is below the dev power floor at weekly frequency; trade balance returned vendor pages only -> no item added
  (refill note R201). No lead, no notification.
- **Next run:** another refill unless the human adds items. Refill yield has been zero for R158-R201; a human decision (new data
  source, e.g. an economic calendar for B6 or quanto-CDS data, or OOS use for B7) would unblock work.

## 2026-11-15 R202 (unattended)
- **Decision:** refill pass (AUTONOMOUS_PROTOCOL step 4): no ready backlog item, no research-batch run queued or unrecorded
  (latest 43541310326 = E049). Angles not yet in research/: previous-week high/low breakout and bid-ask spread changes -> EUR/USD.
  No weekly-extreme study beyond already-logged Caporale-Plastun-Oliinyk; Safa-Maroney (JECD 2012) covers AUD/GBP/CAD only with
  unverified lag -> no item added (refill note R202). No lead, no notification.
- **Next run:** another refill unless the human adds items. Refill yield has been zero for R158-R202; a human decision (new data
  source, e.g. an economic calendar for B6 or quanto-CDS data, or OOS use for B7) would unblock work.

## 2026-11-16 R203 (unattended)
- **Decision:** refill pass (AUTONOMOUS_PROTOCOL step 4): no ready backlog item, no research-batch run queued or unrecorded
  (latest 43541310326 = E049). Angles: US equity close flows and Treasury quarterly refunding -> EUR/USD; both duplicate earlier
  refill notes (R187, R159) -> no item added (refill note R203). No lead, no notification.
- **Housekeeping:** the workspace clone's local `main` had diverged from origin (stale R079-era commits not on origin); reset to
  origin/main, stale commits kept on local branch `backup-stale-main` (not pushed). No repo history changed.
- **Next run:** another refill unless the human adds items. Refill yield has been zero for R158-R203; a human decision (new data
  source, e.g. an economic calendar for B6 or quanto-CDS data, or OOS use for B7) would unblock work.

## 2026-11-16 R204 (unattended)
- **Decision:** refill pass (AUTONOMOUS_PROTOCOL step 4): no ready backlog item, no research-batch run queued or unrecorded
  (latest 43541310326 = E049). Angles: COT positioning (duplicate R082/R120), US-German 2y yield spread (vendor pages only) and
  Heiken Ashi/HASTOC rules (no EUR/USD, no costs) -> no item added (refill note R204). No lead, no notification.
- **Housekeeping:** workspace local `main` again diverged from origin (stale R079-era history); reset to origin/main, stale commits
  kept on local branch `stale-local-main` (not pushed). No repo history changed.
- **Next run:** another refill unless the human adds items. Refill yield has been zero for R158-R204; a human decision (new data
  source, e.g. an economic calendar for B6 or quanto-CDS data, or OOS use for B7) would unblock work.

## 2026-11-16 R205 (unattended)
- **Decision:** refill pass (AUTONOMOUS_PROTOCOL step 4): no ready backlog item, no research-batch run queued or unrecorded
  (latest 43541310326 = E049). Angles: Keltner/ADX intraday rules (only Frömmel-Lampaert 2016, RUB/USD, already logged R184) and
  US early-close holiday sessions (news pages only, ~12 dev dates) -> no item added (refill note R205). No lead, no notification.
- **Housekeeping:** workspace local `main` had diverged from origin again (stale history, shallow clone); worked on a branch from
  origin/main and pushed to main; stale local main kept on local branch `backup-stale-main` (not pushed). No repo history changed.
- **Next run:** another refill unless the human adds items. Refill yield has been zero for R158-R205; a human decision (new data
  source, e.g. an economic calendar for B6 or quanto-CDS data, or OOS use for B7) would unblock work.

## 2026-11-16 R206 (unattended)
- **Decision:** refill pass (AUTONOMOUS_PROTOCOL step 4): no ready backlog item, no research-batch run queued or unrecorded
  (latest 43541310326 = E049). Angles: Twitter sentiment -> EUR/USD (two papers opened: hourly study no significant gain; daily
  study only 1-3 month directional effect, no runner data) and economic surprise index (duplicate of R139) -> no item added
  (refill note R206). No lead, no notification.
- **Housekeeping:** workspace local `main` had diverged from origin again (stale R079-era history); reset to origin/main, stale
  commits kept on local branch `stale-local-backup` (not pushed). No repo history changed.
- **Next run:** another refill unless the human adds items. Refill yield has been zero for R158-R206; a human decision (new data
  source, e.g. an economic calendar for B6 or quanto-CDS data, or OOS use for B7) would unblock work.

## 2026-11-16 R207 (unattended)
- **Decision:** refill pass (AUTONOMOUS_PROTOCOL step 4): no ready backlog item, no research-batch run queued or unrecorded
  (latest 43541310326 = E049). Angles: FX option expiries at the 10:00 NY cut (news pages only, no study, no runner data) and
  candlestick reversal patterns (Alanazi et al. 2020 Cogent abstract only, design UNVERIFIED; equity execution-cost WP) -> no item
  added (refill note R207). No lead, no notification.
- **Housekeeping:** workspace local `main` had diverged from origin again (stale R079-era history); reset to origin/main, stale
  commits kept on local branch `stale-local-main` (not pushed). No repo history changed.
- **Next run:** another refill unless the human adds items. Refill yield has been zero for R158-R207; a human decision (new data
  source, e.g. an economic calendar for B6 or quanto-CDS data, the Alanazi full texts, or OOS use for B7) would unblock work.

## 2026-11-16 R208 (unattended)
- **Decision:** refill pass (AUTONOMOUS_PROTOCOL step 4): no ready backlog item, no research-batch run queued or unrecorded
  (latest 43541310326 = E049). Angles: Markov regime-switching rules -> daily EUR/USD and Williams %R / stochastic oscillator.
  Dueker & Neely (St. Louis Fed WP 2001-021 / JBF) opened: published out-of-sample, cost-adjusted daily rule on a series including
  EUR/USD; Parikakis & Merika (2009) abstract names EUR/USD. Added B60 (dev, 1 trial when it runs) and B61 (val, blocked).
  Williams %R: vendor pages only, not added. No lead, no notification.
- **Why B60 is worth a trial:** price data only, a published mechanism with a fixed horizon (8 days) and cost treatment, and a signal
  distinct from B16 (filtered regime probabilities rather than the sign of a 12-month return). Weak prior (pre-2006 sample, decay);
  power is borderline (published ~2 pips/day vs CI half-width ~2.5-3 pips), stated in the item.
- **Housekeeping:** workspace local `main` had diverged from origin again (shallow clone, stale R079-era history); renamed to local
  branch `stale-main-backup` (not pushed) and recreated `main` from origin/main. No repo history changed.
- **Next run:** take B60 (pre-register as E050, add statsmodels dependency, implement with no-look-ahead and random-walk tests, queue).

## 2026-11-16 R209 (unattended)
- **Decision:** next experiment (AUTONOMOUS_PROTOCOL step 3): no research-batch run queued or unrecorded (latest 43541310326 = E049,
  recorded R157); top `ready` item is B60. Pre-registered as E050 (hypothesis, methodology, record.json, registry row) before any run,
  implemented `fxresearch.markov_switch` + `scripts/run_e050_markov_switch.py` with tests (no-look-ahead with the real statsmodels
  fitter, filter causality, refit schedule, first-fit BLOCKED path, random walk -> no SIGNAL), added statsmodels to pyproject,
  queued via .github/run-requests/batch.sh. B60 -> `running`.
- **Why B60:** only ready item; published out-of-sample cost-adjusted rule, price data only, distinct signal from B16.
- **Implementation choices fixed before data (in methodology.md):** model returns drop pairs with a missing 16:00 quote; refit counter
  runs over all walked trading dates; filtered probabilities from this repo's Hamilton filter with frozen parameters (statsmodels
  used only for fitting); fit failure = exception, non-convergence or non-finite parameters.
- **Housekeeping:** workspace clone was shallow with a stale local `main` (unrelated history); recreated `main` from origin/main.
- **Next run:** collect E050 outputs when the run finishes; apply decide_b16 exactly.

## 2026-11-16 R210 (unattended)
- **State:** research-batch run 43817068619 (E050) completed success; outputs committed by github-actions[bot] (73d73f3), not yet
  recorded. No run queued or in progress. Local `main` was again a stale unrelated history; reset to `origin/main` (old tip kept
  as local branch backup-stale-main, not pushed). pytest 445 passed.
- **Choice:** collect E050 (protocol priority 1). Applied the pre-registered B60 rule (E019 decide_b16) exactly: NONE (mean -1.106
  < 1 pip, CI lower -3.478 < 0, t p 0.7853; not WEAK since mean < 0). No rule or threshold changed.
- **Action:** E050 recorded; B60 `done`, B61 closed unearned (0 trials). Trials dev 260, val 9, total 269. No lead, no notification.
- **Next run:** no `ready` item remains -> backlog refill (protocol priority 4).

## 2026-11-16 R211 (unattended)
- **State:** last research-batch run 43817068619 (E050) already recorded (R210); no run queued or in progress; no `ready` backlog
  item. Local `main` was again a stale unrelated history; reset to `origin/main`. pytest 445 passed.
- **Choice:** backlog refill (protocol priority 4). Angles: ML classifiers on lagged daily returns; Kalman trend rules.
- **Action:** opened Theofilatos et al. (ETASR 2012) full text via a mirror; added B62 (Random Forest, 10 lagged daily returns,
  51 trees, walk-forward refit every 21 dates, 16:00 NY daily hold, dev, 1 trial when it runs, `ready`, decide_b16 rule) and B63
  (val confirmation, `blocked`). Warwick WP 99-89 not opened (permission timeout, not circumvented). Ranked at the bottom (only
  ready item). 0 trials (dev 260, val 9, total 269). No lead, no notification.
- **Next run:** pre-register B62 as E051 (add scikit-learn dependency, module, script, tests incl. no-look-ahead and random walk).

## 2026-11-16 R212 (unattended)
- **Decision:** next experiment (AUTONOMOUS_PROTOCOL step 3): no research-batch run queued or unrecorded (latest 43817068619 = E050,
  recorded R210); top `ready` item is B62. Pre-registered as E051 (hypothesis, methodology, record.json, registry row) before any run,
  implemented `fxresearch.rf_lags` + `scripts/run_e051_rf_lags.py` with 9 tests (no-look-ahead with the real scikit-learn fitter,
  refit schedule and training cutoff, exclusions, first-fit BLOCKED path, random walk -> no SIGNAL, synthetic continuation learned),
  pinned scikit-learn==1.9.1 in pyproject, queued via .github/run-requests/batch.sh. B62 -> `running`.
- **Why B62:** only ready item; published cost-adjusted ML rule on EUR/USD, price data only, nonlinear lag signal not yet tested.
- **Implementation choices fixed before data (in methodology.md):** lags counted in trading-date positions (a missing quote makes the
  affected rows `missing_lag`, no gap skipping); label 0-returns dropped from training; refit counter over all walked dates (as E050);
  fit failure = exception or single-class labels.
- **Housekeeping:** workspace local `main` again had unrelated stale history; worked on local branch `run-2026-11-16` from origin/main
  and pushed to origin main. No repo history changed.
- **Next run:** collect E051 outputs when the run finishes; apply decide_b16 exactly.

## 2026-11-16 R213 (unattended)
- **State:** research-batch run 43840273851 (E051) completed success; outputs committed by github-actions[bot] (32b9e54), not yet
  recorded. No run queued or in progress. Local `main` was again a stale unrelated history; reset to `origin/main`. pytest 454 passed.
- **Choice:** collect E051 (protocol priority 1). Applied the pre-registered B62 rule (E019 decide_b16) exactly: NONE (mean +1.953
  > 1 pip but CI lower -1.244 < 0 and t p 0.0852 > 0.05; not WEAK since neither CI lower > 0 nor p < 0.05). No rule or threshold
  changed; the positive point estimate does not earn B63.
- **Action:** E051 recorded; B62 `done`, B63 closed unearned (0 trials). Trials dev 261, val 9, total 270. No lead, no notification.
- **Next run:** no `ready` item remains -> backlog refill (protocol priority 4).

## 2026-11-16 R214 (unattended)
- **State:** latest research-batch run 43840273851 (E051) completed and recorded (R213); no run queued or in progress. Local `main`
  was again a stale unrelated history; reset to `origin/main`. pytest 454 passed.
- **Choice:** backlog refill (protocol priority 4): no `ready` item.
- **Action:** two angles searched (nearest-neighbour daily predictors; 1-month TSMOM). One paper logged in research/academic_studies.md.
  No item added (reasons in the R214 refill note: non-EUR/USD pre-euro evidence in the same family as B62; 1-month TSMOM is a parameter
  variant of B16). 0 trials. No lead, no notification.
- **Next run:** refill again with angles not yet in research/ or knowledge/.

## 2026-11-16 R215 (unattended)
- **State:** latest research-batch run 43840273851 (E051) completed and recorded (R213); no run queued or in progress. Local `main`
  was again a stale unrelated history; reset to `origin/main` (old tip kept as local branch `stale-local-main`). pytest 454 passed.
- **Choice:** backlog refill (protocol priority 4): no `ready` item.
- **Action:** three angles searched (09:30 NY equity open; daily high-low range; long-maturity forward rates). One paper logged in
  research/academic_studies.md. No item added (reasons in the R215 refill note). 0 trials. No lead, no notification.
- **Next run:** refill again with angles not yet in research/ or knowledge/.

## 2026-11-16 R216 (unattended)
- **State:** latest research-batch run 43840273851 (E051) completed and recorded (R213); no run queued or in progress. Local `main`
  was detached; reset to `origin/main`. pytest 454 passed.
- **Choice:** backlog refill (protocol priority 4): no `ready` item.
- **Action:** two angles searched (ECB speeches -> intraday EUR/USD; round-number price clustering). Two papers logged in
  research/academic_studies.md. No item added (reasons in the R216 refill note). 0 trials. No lead, no notification.
- **Next run:** refill again with angles not yet in research/ or knowledge/.

## 2026-11-16 R217 (unattended)
- **State:** latest research-batch run 43840273851 (E051) completed and recorded (R213); no run queued or in progress. Local HEAD
  was detached at `origin/main` (same commit). pytest 454 passed after reinstalling dev dependencies (statsmodels was missing in the
  fresh workspace; not a repo failure).
- **Choice:** backlog refill (protocol priority 4): no `ready` item.
- **Action:** two angles searched (MAX / extreme-daily-return effect; Treasury yields leading intraday EUR/USD). One paper logged in
  research/academic_studies.md. No item added (reasons in the R217 refill note). 0 trials. No lead, no notification.
- **Observation:** R214-R217 are four consecutive refill passes with no item added; the remaining price-only daily/intraday angles
  mostly re-enter tested families. Next refills should favour data sources the runner can download that are not yet in the repo.

## 2026-11-16 R218 (unattended)
- **State:** latest research-batch run 43840273851 (E051) completed and recorded (R213); no run queued or in progress. Local `main`
  had diverged from `origin/main` (stale clone); saved as local branch `backup-stale-main`, reset to `origin/main`. pytest 454 passed.
- **Choice:** backlog refill (protocol priority 4): no `ready` item.
- **Action:** two angles searched (realized semivariance / signed jumps -> next-day EUR/USD; Hurst / long-memory intraday rules).
  One paper logged in research/academic_studies.md. No item added (reasons in the R218 refill note). 0 trials. No lead, no notification.
- **Next run:** refill focused on a new runner-downloadable data source (R217 observation).

## 2026-11-16 R219 (unattended)
- **State:** latest research-batch run 43840273851 (E051) completed and recorded (R213); no run queued or in progress. Local `main`
  had diverged from `origin/main` again (stale clone); reset to `origin/main` (backup branch kept locally). pytest 454 passed.
- **Choice:** backlog refill (protocol priority 4): no `ready` item.
- **Action:** two angles searched (US retail sales post-release drift; lagged daily VIX from FRED -> next-day EUR/USD). One paper
  logged in research/academic_studies.md. No item added (reasons in the R219 refill note). 0 trials. No lead, no notification.
- **Observation:** six consecutive refills (R214-R219) with no item. The literature angles are close to exhausted; a human decision
  on new data (see R105 data list) would likely add more value than further refill passes.

## 2026-11-16 R220 (unattended)
- **State:** latest research-batch run 43840273851 (E051) completed and recorded (R213); no run queued or in progress. Local `main`
  had diverged from `origin/main` (stale clone); reset to `origin/main` (backup branch kept locally). pytest 454 passed.
- **Choice:** backlog refill (protocol priority 4): no `ready` item.
- **Action:** two angles searched (central-bank blackout period drift; lagged Bitcoin returns -> next-day EUR/USD). Two papers opened
  and logged in research/academic_studies.md. No item added (reasons in the R220 refill note). 0 trials. No lead, no notification.
- **Observation:** seven consecutive refills (R214-R220) with no item; the R219 observation (human decision on new data) stands.

## 2026-11-16 R221 (unattended)
- **State:** latest research-batch run 43840273851 (E051) completed and recorded (R213); no run queued or in progress. Local `main`
  had again diverged from `origin/main` (stale clone); reset to `origin/main` (backup branch kept locally). pytest 454 passed.
- **Choice:** backlog refill (protocol priority 4): no `ready` item.
- **Action:** two angles searched (dollar carry / average forward discount; Parabolic SAR rules). Two papers opened and logged in
  research/academic_studies.md. No item added (reasons in the R221 refill note). 0 trials. No lead, no notification.
- **Observation:** eight consecutive refills (R214-R221) with no item; the R219 observation (human decision on new data) stands.

## 2026-11-16 R222 (unattended)
- **State:** latest research-batch run 43840273851 (E051) completed and recorded (R213); no run queued or in progress. Local clone
  was shallow with a stale `main`; worked from a detached checkout of `origin/main` (stale local branch left untouched). pytest 454 passed.
- **Choice:** backlog refill (protocol priority 4): no `ready` item.
- **Action:** two angles searched (retail-trader positioning; quarter-end FX-swap funding / cross-currency basis). Two sources opened
  and logged in research/academic_studies.md. No item added (reasons in the R222 refill note). 0 trials. No lead, no notification.
- **Observation:** nine consecutive refills (R214-R222) with no item; the R219 observation (human decision on new data) stands.

## 2026-11-16 R223 (unattended)
- **State:** latest research-batch run 43840273851 (E051) completed and recorded (R213); no run queued or in progress. Local `main`
  had diverged from `origin/main`; kept it as branch `backup-local-main-20261116` and worked on a fresh branch from `origin/main`.
  pytest 454 passed.
- **Choice:** backlog refill (protocol priority 4): no `ready` item.
- **Action:** two angles searched (volatility-managed scaling, Moreira-Muir; EVZ euro-vol index -> next-day EUR/USD). One source
  opened and logged in research/academic_studies.md. No item added (reasons in the R223 refill note). 0 trials. No lead, no notification.
- **Observation:** ten consecutive refills (R214-R223) with no item; the R219 observation (human decision on new data) stands.

## 2026-11-16 R224 (unattended)
- **State:** latest research-batch run 43840273851 (E051) completed and recorded (R213); no run queued or in progress. Local `main`
  had again diverged from `origin/main` (50/50); kept it as a local backup branch and reset the working branch to `origin/main`.
  pytest 454 passed.
- **Choice:** backlog refill (protocol priority 4): no `ready` item.
- **Action:** two angles searched (TD Sequential / DeMark exhaustion counts; SuperTrend ATR trailing-band rule). No source qualified as
  evidence; nothing opened or cited. No item added (reasons in the R224 refill note). 0 trials. No lead, no notification.
- **Observation:** eleven consecutive refills (R214-R224) with no item; price-only indicator angles are exhausted. The R219 observation
  (human decision on new data) stands.

## 2026-11-16 R225 (unattended)
- **State:** latest research-batch run 43840273851 (E051) completed and recorded (R213); no run queued or in progress. Local `main`
  had again diverged from `origin/main`; kept it as local branch `stale-local-main-backup` and reset the working branch to
  `origin/main`. pytest 454 passed.
- **Choice:** backlog refill (protocol priority 4): no `ready` item.
- **Action:** two angles searched (BTP-Bund spread changes -> next-day EUR/USD; daily multi-predictor forecast combinations). One
  source opened and logged in research/academic_studies.md. No item added (reasons in the R225 refill note). 0 trials. No lead, no
  notification.
- **Observation:** twelve consecutive refills (R214-R225) with no item. The R219 observation (human decision on new data) stands.

## 2026-11-16 R226 (unattended)
- **Decision:** refill pass (protocol step 4). Run 43840273851 already recorded as E051; no run queued or in progress; no `ready`
  backlog item. Angles chosen because absent from research/ and knowledge/: yield-curve slope / rate-differential changes, and
  wavelet / price-shock reversal. One new source opened and logged (Chen-Tsang 2011). No item added (reasons in the R226 refill note).
  0 trials. No lead, no notification.
- **Observation:** thirteen consecutive refills (R214-R226) with no item. The R219 observation (human decision on new data) stands.

## 2026-11-17 R227 (unattended)
- **Decision:** refill pass (protocol step 4). Run 43840273851 already recorded as E051; no run queued or in progress; no `ready`
  backlog item. Local `main` had again diverged from `origin/main` (shallow clone); reset the working branch to `origin/main`.
  Angles chosen because absent from research/ and knowledge/: natural-gas (TTF) price changes, and cointegration / pairs mean
  reversion. No usable FX evidence found; no item added (reasons in the R227 refill note). 0 trials. No lead, no notification.
- **Observation:** fourteen consecutive refills (R214-R227) with no item. The R219 observation (human decision on new data) stands.

## 2026-11-17 R228 (unattended)
- **Decision:** refill pass (protocol step 4). Run 43840273851 already recorded as E051; no run queued or in progress; no `ready`
  backlog item. Local `main` had again diverged from `origin/main` (shallow clone); reset the working branch to `origin/main`.
  Angles chosen because absent from research/ and knowledge/: variance risk premium, and tick-direction imbalance. No usable
  evidence for a pre-registrable EUR/USD item; no item added (reasons in the R228 refill note). 0 trials. No lead, no notification.
- **Observation:** fifteen consecutive refills (R214-R228) with no item. The R219 observation (human decision on new data) stands.

## 2026-11-17 R229 (unattended)
- **Decision:** refill pass (protocol step 4). Run 43840273851 already recorded as E051; no run queued or in progress; no `ready`
  backlog item. Local `main` had again diverged from `origin/main` (shallow clone); reset the working branch to `origin/main`.
  Angles chosen because absent from research/ and knowledge/: Kaufman adaptive MA / efficiency ratio, and Aroon / CCI rules. No
  usable evidence for a pre-registrable EUR/USD item; no item added (reasons in the R229 refill note). 0 trials. No lead, no notification.
- **Observation:** sixteen consecutive refills (R214-R229) with no item. The R219 observation (human decision on new data) stands.

## 2026-11-17 R230 (unattended)
- **State:** no `ready` or `running` backlog item; last research-batch run 43840273851 already recorded as E051; no run queued or in
  progress. Protocol step 4 (refill). Local `main` had diverged from `origin/main` (stale clone); kept it as branch `stale-local-main`
  and reset the working branch to `origin/main`.
  Angles chosen because absent from research/ and knowledge/: financial-stress indices and Fed/US-bank dollar liquidity. No usable
  evidence for a pre-registrable directional EUR/USD item; no item added (reasons in the R230 refill note). 0 trials. No lead, no notification.
- **Observation:** seventeen consecutive refills (R214-R230) with no item. The R219 observation (human decision on new data) stands.

## 2026-11-17 R232 (unattended)
- **State:** no `ready` or `running` backlog item; last research-batch run 43840273851 already recorded as E051; no run queued or in
  progress. Protocol step 4 (refill). Local `main` had again diverged from `origin/main` (stale clone, 50 old commits); kept it as
  branch `stale-local-main-backup` (local only, not pushed) and reset to `origin/main`.
  Angles chosen because absent from research/ and knowledge/: VPIN / order-flow toxicity and triangular-arbitrage deviations. No usable
  evidence for a pre-registrable directional EUR/USD item; no item added (reasons in the R232 refill note). 0 trials. No lead, no notification.
- **Observation:** nineteen consecutive refills (R214-R232) with no item. The R219 observation (human decision on new data) stands.

## 2026-11-17 R233 (unattended)
- **State:** no `ready` or `running` backlog item; last research-batch run 43840273851 already recorded as E051; no run queued or in
  progress. Protocol step 4 (refill). Local `main` again diverged from `origin/main` (stale clone); worked on a branch from `origin/main`.
  Angles chosen because absent from research/ and knowledge/: geopolitical risk (GPR) index and Hawkes / self-exciting clustering.
  No usable evidence for a pre-registrable directional EUR/USD item; no item added (reasons in the R233 refill note). 0 trials. No lead, no notification.
- **Observation:** twenty consecutive refills (R214-R233) with no item. The R219 observation (human decision on new data) stands.

## 2026-11-17 R234 (unattended)
- **State:** no `ready` or `running` backlog item; last research-batch run 43840273851 already recorded as E051; no run queued or in
  progress. Protocol step 4 (refill). Local `main` again diverged from `origin/main` (stale clone); reset to `origin/main`, old local
  commits kept on local branch `stale-local-main-backup` (not pushed).
  Angles chosen because absent from research/ and knowledge/: US TIC monthly release and cross-border M&A flows.
  No usable evidence for a pre-registrable directional EUR/USD item; no item added (reasons in the R234 refill note). 0 trials. No lead, no notification.
- **Observation:** twenty-one consecutive refills (R214-R234) with no item. The R219 observation (human decision on new data) stands.

## 2026-11-17 R235 (unattended)
- **State:** no `ready` or `running` backlog item; last research-batch run 43840273851 already recorded as E051; no run queued or in
  progress. Protocol step 4 (refill). Local `main` had diverged from `origin/main` again (stale clone); worked on a local branch
  `work` created from `origin/main` and pushed to `main`; stale local commits left untouched.
  Angles chosen because absent from research/ and knowledge/: euro-area sovereign rating announcements and harmonic / Elliott-wave patterns.
  No usable evidence for a pre-registrable directional EUR/USD item; no item added (reasons in the R235 refill note). 0 trials. No lead, no notification.
- **Observation:** twenty-two consecutive refills (R214-R235) with no item. The R219 observation (human decision on new data) stands.

## 2026-11-17 R236 (unattended)
- **State:** no `ready` or `running` backlog item; last research-batch run 43840273851 already recorded as E051; no run queued or in
  progress. Protocol step 4 (refill). Local `main` had diverged from `origin/main` (stale clone); saved it as local branch
  `stale-local-main-backup` and reset `main` to `origin/main`.
  Angles chosen because absent from research/ and knowledge/: point-and-figure charting rules and pin-bar / single-candle price action.
  No usable evidence for a pre-registrable directional EUR/USD item; no item added (reasons in the R236 refill note). 0 trials. No lead, no notification.
- **Observation:** twenty-three consecutive refills (R214-R236) with no item. The R219 observation (human decision on new data) stands.

## 2026-11-17 R237 (unattended)
- **State:** no `ready` or `running` backlog item; last research-batch run 43840273851 already recorded as E051; no run queued or in
  progress. Protocol step 4 (refill). Local `main` was again diverged from `origin/main` (stale clone); reset to `origin/main`
  (backup branch from R236 already exists).
  Angles chosen because absent from research/ and knowledge/: Vortex / Chaikin Money Flow rules and lagged VSTOXX -> next-day EUR/USD.
  No usable evidence for a pre-registrable directional EUR/USD item; no item added (reasons in the R237 refill note). 0 trials. No lead, no notification.
- **Observation:** twenty-four consecutive refills (R214-R237) with no item. The R219 observation (human decision on new data) stands.

## 2026-11-17 R238 (unattended)
- **State:** no `ready` or `running` backlog item; last research-batch run 43840273851 already recorded as E051; no run queued or in
  progress. Protocol step 4 (refill). Local `main` had again diverged from `origin/main` (stale clone); saved a backup branch and
  reset `main` to `origin/main`. statsmodels was missing in the workspace until `pip install -e ".[dev]"`; then pytest 454 passed.
  Angles chosen because absent from research/ and knowledge/: US debt-ceiling resolutions and G7 FX communiqués -> EUR/USD drift.
  No usable evidence for a pre-registrable directional EUR/USD item; no item added (reasons in the R238 refill note). 0 trials. No lead, no notification.
- **Observation:** twenty-five consecutive refills (R214-R238) with no item. The R219 observation (human decision on new data) stands.

## 2026-11-17 R239 (unattended)
- **State:** no `ready` or `running` backlog item; last research-batch run 43840273851 already recorded as E051; no run queued or in
  progress. Protocol step 4 (refill). Local clone was on a detached HEAD; checked out `main` and reset to `origin/main`. pytest 454 passed.
  Angles chosen because absent from research/ and knowledge/: FOMC minutes releases and German Ifo/ZEW releases -> later EUR/USD drift.
  No usable evidence for a pre-registrable directional EUR/USD item; no item added (reasons in the R239 refill note). 0 trials. No lead, no notification.
- **Observation:** twenty-six consecutive refills (R214-R239) with no item. The R219 observation (human decision on new data) stands.

## 2026-11-17 R240 (unattended)
- **State:** no `ready` or `running` backlog item; last research-batch run 43840273851 already recorded as E051; no run queued or in
  progress. Protocol step 4 (refill). Local `main` had unrelated stale history vs `origin/main`; kept it as local branch
  `stale-local-main` (not pushed) and reset `main` to `origin/main`. pytest 454 passed.
  Angles chosen because absent from research/ and knowledge/: entropy / time-varying efficiency regime filters and episodic
  (adaptive-markets) daily FX predictability. No usable evidence for a pre-registrable directional EUR/USD item; no item added
  (reasons in the R240 refill note). 0 trials. No lead, no notification.
- **Observation:** twenty-seven consecutive refills (R214-R240) with no item. The R219 observation (human decision on new data) stands.

## 2026-11-17 R241 (unattended)
- **State:** no `ready` or `running` backlog item; last research-batch run 43840273851 already recorded as E051; no run queued or in
  progress. Protocol step 4 (refill). Local clone was shallow and stale vs `origin/main`; reset `main` to `origin/main` (no local
  unpushed work). pytest 454 passed.
  Angles chosen because absent from research/ and knowledge/: US real-yield (TIPS/linker) changes and intraday equity-futures
  lead-lag -> EUR/USD. No usable evidence for a pre-registrable directional EUR/USD item; no item added (reasons in the R241
  refill note). 0 trials. No lead, no notification.
- **Observation:** twenty-eight consecutive refills (R214-R241) with no item. The R219 observation (human decision on new data) stands.

## 2026-11-17 R242 (unattended)
- **Decision:** no ready item, no research-batch run queued or in progress (latest 43840273851, completed, recorded as E051).
  Protocol step 4 (refill). Local `main` had diverged from `origin/main` (old history); worked on a detached checkout of
  `origin/main`, local branch left untouched. pytest 454 passed.
  Angles: central-bank speeches -> later EUR/USD drift, and US Treasury auction results -> USD reaction. No usable EUR/USD evidence;
  no item added (reasons in the R242 refill note). 0 trials. No lead, no notification.
- **Observation:** twenty-nine consecutive refills (R214-R242) with no item. The R219 observation (human decision on new data) stands.

## 2026-11-17 R243 (unattended)
- **Decision:** no ready item, no research-batch run queued or in progress (latest 43840273851, completed, recorded as E051).
  Protocol step 4 (refill). Local `main` had again diverged from `origin/main` (old history); kept it as local branch
  `stale-local-main` and reset the working `main` to `origin/main`. pytest 454 passed.
  Angles: ECB BLS / Fed SLOOS releases and euro-area balance-of-payments releases -> EUR/USD. No usable EUR/USD evidence;
  no item added (reasons in the R243 refill note). 0 trials. No lead, no notification.
- **Observation:** thirty consecutive refills (R214-R243) with no item. The R219 observation (human decision on new data) stands.

## 2026-11-17 R244 (unattended)
- **Decision:** no ready item, no research-batch run queued or in progress (latest 43840273851, completed, recorded as E051).
  Protocol step 4 (refill). Local `main` was again a stale shallow history unrelated to `origin/main`; reset the working `main`
  to `origin/main` (the old local commits are older shallow copies). pytest 454 passed.
  Angles: US equity closing-auction flows and CME FX futures settlement window -> EUR/USD. No new EUR/USD evidence;
  no item added (reasons in the R244 refill note). 0 trials. No lead, no notification.
- **Observation:** thirty-one consecutive refills (R214-R244) with no item. The R219 observation (human decision on new data) stands.

## 2026-11-17 R245 (unattended)
- **Decision:** no ready item, no research-batch run queued or in progress (latest 43840273851, completed, recorded as E051).
  Protocol step 4 (refill). Local `main` was again a stale history diverged from `origin/main`; worked on a detached checkout of
  `origin/main` and pushed to `main` from there. pytest 454 passed.
  Angles: euro-area sovereign spread / redenomination risk and USD funding stress -> EUR/USD. No verified EUR/USD evidence;
  no item added (reasons in the R245 refill note). 0 trials. No lead, no notification.
- **Observation:** thirty-two consecutive refills (R214-R245) with no item. The R219 observation (human decision on new data) stands.

## 2026-11-17 R246 (unattended)
- **Decision:** no ready item, no research-batch run queued or in progress (latest 43840273851, completed, recorded as E051).
  Protocol step 4 (refill). Local `main` was again a stale history diverged from `origin/main`; worked on a detached checkout of
  `origin/main` and pushed to `main` from there. pytest 454 passed.
  Angles: US Treasury Quarterly Refunding Announcement and ECB Sintra / Jackson Hole speeches -> EUR/USD. No new EUR/USD
  evidence; no item added (reasons in the R246 refill note). 0 trials. No lead, no notification.
- **Observation:** thirty-three consecutive refills (R214-R246) with no item. The R219 observation (human decision on new data) stands.

## 2026-11-17 R247 (unattended)
- **Decision:** no ready item, no research-batch run queued or in progress (latest 43840273851, completed, recorded as E051).
  Protocol step 4 (refill). Local `main` was a stale shallow history; reset to `origin/main` before work. pytest 454 passed.
  Angles: consensus / professional FX forecasts and carry-trade unwind -> EUR/USD. No new daily/intraday EUR/USD evidence;
  no item added (reasons in the R247 refill note). 0 trials. No lead, no notification.
- **Observation:** thirty-four consecutive refills (R214-R247) with no item. The R219 observation (human decision on new data) stands.

## 2026-11-17 R248 (unattended)
- **Decision:** no ready item, no research-batch run queued or in progress (latest 43840273851, completed, recorded as E051).
  Protocol step 4 (refill). Local `main` was again a stale history diverged from `origin/main`; reset to `origin/main` (backup
  branch kept locally). pytest 454 passed.
  Angles: Wikipedia page-view attention and daily high-low range -> EUR/USD. No verified EUR/USD evidence; no item added
  (reasons in the R248 refill note). 0 trials. No lead, no notification.
- **Observation:** thirty-five consecutive refills (R214-R248) with no item. The R219 observation (human decision on new data) stands.

## 2026-11-17 R249 (unattended)
- **Decision:** no ready item, no research-batch run queued or in progress (latest 43840273851, completed, recorded as E051).
  Protocol step 4 (refill). Local `main` was again a stale history diverged from `origin/main`; reset to `origin/main` (backup
  branch kept locally). pytest 454 passed.
  Angles: US durable goods orders release and EVZ (euro implied-volatility index) changes -> EUR/USD. No verified lagged EUR/USD
  evidence; no item added (reasons in the R249 refill note). 0 trials. No lead, no notification.
- **Observation:** thirty-six consecutive refills (R214-R249) with no item. The R219 observation (human decision on new data) stands.

## 2026-11-17 R250 (unattended)
- **Decision:** no ready item, no research-batch run queued or in progress (latest 43840273851, completed, recorded as E051).
  Protocol step 4 (refill). pytest 454 passed.
  Angles: flash PMI releases and lagged EUR/CHF safe-haven returns -> EUR/USD. No verified lagged EUR/USD evidence; no item
  added (reasons in the R250 refill note). 0 trials. No lead, no notification.
- **Observation:** thirty-seven consecutive refills (R214-R250) with no item. The R219 observation (human decision on new data) stands.

## 2026-11-18 R251 (unattended)
- **Decision:** no ready item, no research-batch run queued or in progress (latest 43840273851, completed, recorded as E051).
  Protocol step 4 (refill). pytest 454 passed.
  Angles: Monday / day-of-week effect and quarter-end rebalancing flows -> EUR/USD. No verified out-of-sample EUR/USD evidence;
  no item added (reasons in the R251 refill note). 0 trials. No lead, no notification.
- **Observation:** thirty-eight consecutive refills (R214-R251) with no item. The R219 observation (human decision on new data) stands.

## 2026-11-18 R252 (unattended)
- **Decision:** no ready item, no research-batch run queued or in progress (latest 43840273851, completed, recorded as E051).
  Protocol step 4 (refill). pytest 454 passed.
  Angles: ECB asset-purchase announcements and Japanese fiscal-year-end flows -> EUR/USD. No verified lagged EUR/USD evidence;
  both below the R090 power floor; no item added (reasons in the R252 refill note). 0 trials. No lead, no notification.
- **Observation:** thirty-nine consecutive refills (R214-R252) with no item. The R219 observation (human decision on new data) stands.

## 2026-11-18 R253 (unattended)
- **Decision:** no ready item, no research-batch run queued or in progress (latest 43840273851, completed, recorded as E051).
  Protocol step 4 (refill). pytest 454 passed.
  Angles: Ehlers/Hilbert cycle indicators and OU/z-score intraday mean reversion -> EUR/USD. No verified EUR/USD evidence;
  no item added (reasons in the R253 refill note). 0 trials. No lead, no notification.
- **Observation:** forty consecutive refills (R214-R253) with no item. The R219 observation (human decision on new data) stands.

## 2026-11-18 R254 (unattended)
- **Decision:** no ready item, no research-batch run queued or in progress (latest 43840273851, completed, recorded as E051).
  Protocol step 4 (refill). pytest 454 passed.
  Angles: abnormal FX volume and currency-futures open interest -> EUR/USD. (a) duplicates E033 (Cespa et al. already tested);
  (b) monthly, in-sample, data not in pipeline; no item added (reasons in the R254 refill note). 0 trials. No lead, no notification.
- **Observation:** forty-one consecutive refills (R214-R254) with no item. The R219 observation (human decision on new data) stands.

## 2026-11-18 R256 (unattended)
- **State:** no `ready` backlog item; no research-batch run queued or in progress (last run 43840273851 recorded as E051). Step = refill.
  Angles: euro-area/German industrial production release drift and intraday bond-futures lead-lag -> EUR/USD. (a) news pages only;
  (b) millisecond lead, no tradeable horizon, data not in pipeline; no item added (reasons in the R256 refill note). 0 trials. No lead, no notification.
- **Observation:** forty-three consecutive refills (R214-R256) with no item. The R219 observation (human decision on new data) stands.

## 2026-11-18 R257 (unattended)
- **State:** no `ready` backlog item; no research-batch run queued or in progress (last run 43840273851 recorded as E051). Step = refill.
  Angles: minute-of-hour / top-of-hour intraday seasonality and deep reinforcement learning intraday EUR/USD trading. (a) descriptive
  1997 DEM/USD study only; (b) results vanish at sub-SPEC-4 spreads, no held-out test; no item added (reasons in the R257 refill note).
  0 trials. No lead, no notification.
- **Observation:** forty-four consecutive refills (R214-R257) with no item. The R219 observation (human decision on new data) stands.

## 2026-11-18 R258 (unattended)
- **State:** no `ready` backlog item; no research-batch run queued or in progress (last run 43840273851 recorded as E051). Step = refill.
  Angles: Chinese macro releases -> EUR/USD and fundamentals/nowcast short-run EUR/USD forecasting. (a) contemporaneous surprise
  reaction only; (b) out-of-sample weekly gains claimed but needs a real-time macro panel not in the pipeline; no item added (reasons
  in the R258 refill note). 0 trials. No lead, no notification.
- **Observation:** forty-five consecutive refills (R214-R258) with no item. The R219 observation (human decision on new data) stands;
  BdE WP 1203 is one concrete candidate if a macro data source is ever approved.

## 2026-11-18 R259 (unattended)
- **State:** no `ready` backlog item; no research-batch run queued or in progress (last run 43840273851 recorded as E051). Step = refill.
  Angles: FX disposition effect -> EUR/USD and limit-order-book imbalance -> EUR/USD. (a) trader behaviour only, no price-pattern test;
  (b) contemporaneous price impact only, order-book data not in pipeline; no item added (reasons in the R259 refill note). 0 trials.
  No lead, no notification.
- **Observation:** forty-six consecutive refills (R214-R259) with no item. The R219 observation (human decision on new data) stands.

## 2026-11-18 R260 (unattended)
- **State:** no `ready` backlog item; no research-batch run queued or in progress (last run 43840273851 recorded as E051). Step = refill.
  Angles: Fed stress-test release -> EUR/USD and transformer models for EUR/USD. (a) no FX study found; (b) daily, test-block window
  selection, ML-on-lags family already NONE (E051); no item added (reasons in the R260 refill note). 0 trials. No lead, no notification.
- **Observation:** forty-seven consecutive refills (R214-R260) with no item. The R219 observation (human decision on new data) stands.

## 2026-11-18 R261 (unattended)
- **State:** no `ready` backlog item; no research-batch run queued or in progress (last run 43840273851 recorded as E051). Step = refill.
  Angles: US Treasury FX report / manipulator designations -> EUR/USD and OPEC decisions -> EUR/USD. (a) news only, too few events;
  (b) no verified FX study (one candidate behind a bot check, not circumvented); no item added (reasons in the R261 refill note).
  0 trials. No lead, no notification.
- **Observation:** forty-eight consecutive refills (R214-R261) with no item. The R219 observation (human decision on new data) stands.

## 2026-11-18 R262 (unattended)
- **State:** no `ready` backlog item; no research-batch run queued or in progress (last run 43840273851 recorded as E051). Step = refill.
  Angles: US early-close/half-day holiday sessions -> EUR/USD and geomagnetic storms -> EUR/USD. (a) liquidity only, too few events;
  (b) no verified FX return study (only a volatility-spillover paper); no item added (reasons in the R262 refill note).
  0 trials. No lead, no notification.
- **Observation:** forty-nine consecutive refills (R214-R262) with no item. The R219 observation (human decision on new data) stands.

## 2026-11-18 R263 (unattended)
- **State:** no `ready` backlog item; no research-batch run queued or in progress (last run 43840273851 recorded as E051). Step = refill.
  Angles: euro-area bank equity returns -> next-day EUR/USD and news-sentiment indices -> EUR/USD. (a) no verified FX study;
  (b) Kebe-Uhl 2024 (abstract) supports intraday news-sentiment predictability but needs a news feed not in the pipeline; no item added
  (reasons in the R263 refill note). 0 trials. No lead, no notification.
- **Observation:** fifty consecutive refills (R214-R263) with no item. The R219 observation (human decision on new data) stands.

## 2026-11-18 R264 (unattended)
- **State:** no `ready` backlog item; no research-batch run queued or in progress (last run 43840273851 recorded as E051). Step = refill.
  Angles: US tariff announcements -> later EUR/USD drift and BTP-Bund spread -> next-day EUR/USD. (a) BoE SWP 1,139 (2025) shows
  daily multi-week USD effects whose sign depends on later retaliation (look-ahead), dev-only events and no val episode; (b) commentary
  only. No item added (reasons in the R264 refill note). 0 trials. No lead, no notification.
- **Observation:** fifty-one consecutive refills (R214-R264) with no item. The R219 observation (human decision on new data) stands.

## 2026-11-18 R265 (unattended)
- **State:** no `ready` backlog item; no research-batch run queued or in progress (last run 43840273851 recorded as E051). Step = refill.
  Angles: stablecoin flows -> EUR/USD and ECB quiet period -> EUR/USD drift. (a) BIS WP 1340 is a causal IV study, EM-focused,
  2021-2025 only; (b) CEPR DP15735 uses confidential breach data with no FX direction result. No item added (reasons in the R265
  refill note). 0 trials. No lead, no notification.
- **Observation:** fifty-two consecutive refills (R214-R265) with no item. The R219 observation (human decision on new data) stands.

## 2026-11-18 R266 (unattended)
- **State:** no `ready` backlog item; no research-batch run queued or in progress (last run 43840273851 recorded as E051). Step = refill.
  Angles: European cash-equity open -> EUR/USD and German state CPI releases -> EUR/USD. (a) no verified cash-open study; Cagliesi et
  al. (2014) is an in-sample EGARCH news model; (b) only broker commentary plus Norges Bank Staff Memo 5/2026 (contemporaneous, no
  forecasting test). No item added (reasons in the R266 refill note). 0 trials. No lead, no notification.
- **Observation:** fifty-three consecutive refills (R214-R266) with no item. The R219 observation (human decision on new data) stands.

## 2026-11-18 R267 (unattended)
- **State:** no `ready` backlog item; no research-batch run queued or in progress (last run 43840273851 recorded as E051). Step = refill.
  Angles: FX option dealer gamma / strike pinning -> EUR/USD and EU ETS carbon returns -> next-day EUR/USD. (a) trade press only, no
  study; (b) arXiv 2406.05094 models EUR/USD as a driver of carbon prices, not the reverse. No item added (reasons in the R267 refill
  note). 0 trials. No lead, no notification.
- **Observation:** fifty-four consecutive refills (R214-R267) with no item. The R219 observation (human decision on new data) stands.

## 2026-11-18 R268 (unattended)
- **State:** no `ready` backlog item; no research-batch run queued or in progress (last run 43840273851 recorded as E051). Step = refill.
  Angles: Fed dollar swap-line usage -> EUR/USD and TARGET2 balances -> EUR/USD. (a) Kloks (2025) studies FX-swap spreads, not spot
  direction; (b) Bettendorf-Jochem (2023) has no FX variable. No item added (reasons in the R268 refill note). 0 trials. No lead,
  no notification.
- **Observation:** fifty-five consecutive refills (R214-R268) with no item. The R219 observation (human decision on new data) stands.

## 2026-11-18 R269 (unattended)
- **State:** no `ready` backlog item; no research-batch run queued or in progress (last run 43840273851 recorded as E051). Step = refill.
  Angles: euro-area government bond auctions -> EUR/USD and institutional FX hedge-ratio changes -> EUR/USD. (a) DNB WP 674 has no FX
  variable; (b) Bräuer-Hau (2022) is contemporaneous/monthly with no OOS test. No item added (reasons in the R269 refill note).
  0 trials. No lead, no notification.
- **Observation:** fifty-six consecutive refills (R214-R269) with no item. The R219 observation (human decision on new data) stands.

## 2026-11-18 R271 (unattended)
- **State:** no `ready` backlog item; no research-batch run queued or in progress (last run 43840273851 recorded as E051). Step = refill.
  Angles: Brexit/UK political shocks -> later EUR/USD and ECB policymaker speeches -> EUR/USD drift. (a) Dao et al. (2019) studies
  correlation/volatility transmission around one vote; (b) ECB Blog (Sep 2026) measures contemporaneous reactions only. No item added
  (reasons in the R271 refill note). 0 trials. No lead, no notification.
- **Observation:** fifty-eight consecutive refills (R214-R271) with no item. The R219 observation (human decision on new data) stands.

## 2026-11-18 R272 (unattended)
- **State:** no `ready` backlog item; no research-batch run queued or in progress (last run 43840273851 recorded as E051). Step = refill.
  Angles: US quarterly tax dates / TGA cash drains -> EUR/USD and Chinese Lunar New Year -> EUR/USD. (a) FEDS Note (2019) is descriptive
  TGA/reserves data, no FX; (b) Yuan-Gupta (2014) tests Asian equities only. No item added (reasons in the R272 refill note). 0 trials.
  No lead, no notification.
- **Observation:** fifty-nine consecutive refills (R214-R272) with no item. The R219 observation (human decision on new data) stands.

## 2026-11-18 R273 (unattended)
- **State:** no `ready` backlog item; no research-batch run queued or in progress (last run 43840273851 recorded as E051). Step = refill.
  Angles: SNB policy decisions -> EUR/USD and Tokyo lunch-hour liquidity -> EUR/USD. (a) Borner SNB WP 2025-01 is a contemporaneous
  event study, no forecast/cost test; (b) Ito-Lyons-Melvin (1998) is volatility only. No item added (reasons in the R273 refill note).
  0 trials. No lead, no notification.
- **Observation:** sixty consecutive refills (R214-R273) with no item. The R219 observation (human decision on new data) stands.

## 2026-11-18 R274 (unattended)
- **State:** no `ready` backlog item; no research-batch run queued or in progress (last run 43840273851 recorded as E051). Step = refill.
  Angles: regime-switching intraday direction and FX dealer-inventory reversal -> EUR/USD. (a) Chaudhary arXiv 2606.06190 is a
  volatility-regime tool with an uncosted IC of 0.025, overlapping E050 (NONE); (b) all dealer-inventory/fix hits already logged.
  No item added (reasons in the R274 refill note). 0 trials. No lead, no notification.
- **Observation:** sixty-one consecutive refills (R214-R274) with no item. The R219 observation (human decision on new data) stands.

## 2026-11-19 R275 (unattended)
- **State:** no `ready` backlog item; no research-batch run queued or in progress (last run 43840273851 recorded as E051). Step = refill.
  Angles: turn-of-the-year / January effect and asymmetric volatility -> EUR/USD. (a) Kumar (SEF 2018) reports calendar effects
  vanishing after 2005 and gives ~6 dev Januaries; (b) Cho-Rho (2022) and Gkillas-Gupta-Pierdzioch (2019) are volatility forecasting
  only, and realized skew -> direction is already NONE (E044). No item added (reasons in the R275 refill note). 0 trials. No lead,
  no notification.
- **Observation:** sixty-two consecutive refills (R214-R275) with no item. The R219 observation (human decision on new data) stands.


## 2026-11-19 R277 (unattended)
- **State:** no research-batch run queued or in progress (last run 43840273851, recorded as E051); no `ready` backlog item -> refill (protocol step 4).
- **Choice:** angles not yet logged: FX settlement-holiday / CLS settlement risk -> EUR/USD, and weekly Fed reserve-balance changes -> next-week EUR/USD.
  (a) IMF WP/2026/156 is CEE-only in-sample DiD with no EUR/USD direction; (b) data series and commentary only. No item added (reasons in the R277 refill note). 0 trials. No lead, no notification.
- **Observation:** sixty-four consecutive refills (R214-R277) with no item. The R219 observation (human decision on new data) stands.

## 2026-11-19 R278 (unattended)
- **State:** no research-batch run queued or in progress (last run 43840273851, recorded as E051); no `ready` backlog item -> refill (protocol step 4).
- **Choice:** angles not yet logged: MOVE (Treasury implied vol) -> next-day EUR/USD, and vol-of-vol / FX volatility risk premia -> later EUR/USD.
  (a) commentary only; (b) BCB WP 455 is in-sample monthly index regressions with no EUR/USD target. No item added (reasons in the R278 refill note). 0 trials. No lead, no notification.
- **Observation:** sixty-five consecutive refills (R214-R278) with no item. The R219 observation (human decision on new data) stands.

## 2026-11-19 R279 (unattended)
- **State:** no research-batch run queued or in progress (last run 43840273851, recorded as E051); no `ready` backlog item -> refill (protocol step 4).
- **Choice:** angles not yet logged: stock-bond correlation regime -> EUR/USD, and the "dollar smile" (USD vs US equity drawdowns).
  (a) Phylaktis-Yamani JEF 2025 finds no developed-market FX predictability from stock/bond returns; (b) commentary only. No item added (reasons in the R279 refill note). 0 trials. No lead, no notification.
- **Observation:** sixty-six consecutive refills (R214-R279) with no item. The R219 observation (human decision on new data) stands.

## 2026-11-19 R280 (unattended)
- **State:** no research-batch run queued or in progress (last run 43840273851, recorded as E051); no `ready` backlog item -> refill (protocol step 4).
- **Choice:** angles not yet logged: EPFR fund flows -> later EUR/USD, and central-bank reserve diversification (COFER) -> EUR/USD.
  (a) Li-de Haan-Scholtens OER 2018 is an in-sample monthly contemporaneous panel; (b) Gefang-Hall-Tavlas 2026 models annual reserve shares, not FX returns. No item added (reasons in the R280 refill note). 0 trials. No lead, no notification.
- **Observation:** sixty-seven consecutive refills (R214-R280) with no item. The R219 observation (human decision on new data) stands.

## 2026-11-19 R281 (unattended)
- **State:** no research-batch run queued or in progress (last run 43840273851, recorded as E051); no `ready` backlog item -> refill (protocol step 4).
- **Choice:** angles not yet logged: FX option barrier levels -> EUR/USD spot, and air pollution / investor mood -> EUR/USD.
  (a) Jessen-Poulsen QF 2013 is a barrier-option pricing study with no spot-direction test; (b) Heyes-Neidell-Saberian NBER WP 22753 covers equities only. No item added (reasons in the R281 refill note). 0 trials. No lead, no notification.
- **Observation:** sixty-eight consecutive refills (R214-R281) with no item. The R219 observation (human decision on new data) stands.

## 2026-11-19 R282 (unattended)
- **State:** no research-batch run queued or in progress (last run 43840273851, recorded as E051); no `ready` backlog item -> refill (protocol step 4).
- **Choice:** angles not yet logged: US high-yield credit-spread changes -> EUR/USD, and US yield-curve slope -> EUR/USD.
  (a) Rossi Júnior Insper BEWP 198/2014 has no euro and uses contemporaneous fundamentals, no costs; Della Corte-Jeanneret-Patelli already logged; (b) Chen-Tsang already logged. No item added (reasons in the R282 refill note). 0 trials. No lead, no notification.
- **Observation:** sixty-nine consecutive refills (R214-R282) with no item. The R219 observation (human decision on new data) stands.

## 2026-11-19 R283 (unattended)
- **State:** no research-batch run queued or in progress (last run 43840273851, recorded as E051); no `ready` backlog item -> refill (protocol step 4).
- **Choice:** angles not yet logged: FOMC blackout period -> USD drift, and US-German 2-year yield-spread changes -> next-day EUR/USD.
  (a) Fed IFDP note 2017 is same-day dollar-index sensitivity only; Karnaukh/Borisenko-Pozdeev already logged; (b) commentary only. No item added (reasons in the R283 refill note). 0 trials. No lead, no notification.
- **Observation:** seventy consecutive refills (R214-R283) with no item. The R219 observation (human decision on new data) stands.

## 2026-11-19 R284 (unattended)
- **State:** no research-batch run queued or in progress (last run 43840273851, recorded as E051); no `ready` backlog item -> refill (protocol step 4).
- **Choice:** angles not yet logged: Japanese retail FX margin-trader positioning -> EUR/USD, and the Eurosystem weekly financial statement -> EUR/USD.
  (a) Hayo-Iwatsubo 2019 is a trader-profitability survey, no return-prediction test; (b) statements only, no study. No item added (reasons in the R284 refill note). 0 trials. No lead, no notification.
- **Observation:** seventy-one consecutive refills (R214-R284) with no item. The R219 observation (human decision on new data) stands.

## 2026-11-19 R285 (unattended)
- **State:** no research-batch run queued or in progress (last run 43840273851, recorded as E051); no `ready` backlog item -> refill (protocol step 4).
- **Choice:** angles not yet logged: same-calendar-month return seasonality -> EUR/USD, and volatility-managed currency momentum -> EUR/USD.
  (a) Keloharju et al. 2014 has no currencies; (b) Barroso et al. 2018 is a monthly cross-sectional overlay with no EUR/USD result. No item added (reasons in the R285 refill note). 0 trials. No lead, no notification.
- **Observation:** seventy-two consecutive refills (R214-R285) with no item. The R219 observation (human decision on new data) stands.

## 2026-11-19 R287 (unattended)
- **State:** no research-batch run queued or in progress (last run 43840273851, recorded as E051); no `ready` backlog item -> refill (protocol step 4).
- **Choice:** angles not yet logged: euro-area flash HICP release -> intraday EUR/USD, and FX volatility risk premium -> later EUR/USD.
  (a) news pages only, no study; (b) DP9549 family already logged, implied-vol data not in pipeline. No item added (reasons in the R287 refill note). 0 trials. No lead, no notification.
- **Observation:** seventy-four consecutive refills (R214-R287) with no item. The R219 observation (human decision on new data) stands.

## 2026-11-19 R288 (unattended)
- **State:** no research-batch run queued or in progress (last run 43840273851, recorded as E051); no `ready` backlog item -> refill (protocol step 4).
- **Choice:** angles not yet logged: ARIMA / univariate forecasts -> next-day EUR/USD, and wavelet-decomposition forecasts -> EUR/USD.
  (a) Costantini et al. 2016 abstract only (macro models, limited gain); (b) no new verified source. No item added (reasons in the R288 refill note). 0 trials. No lead, no notification.
- **Observation:** seventy-five consecutive refills (R214-R288) with no item. The R219 observation (human decision on new data) stands.

## 2026-11-19 R289 (unattended)
- **State:** no `ready` backlog item; no research-batch run queued or in progress (last run 43840273851, recorded as E051). Protocol step 4 (refill).
- **Choice:** angles not yet logged: Reddit / social-media attention -> EUR/USD, and calendar superstition effects -> EUR/USD.
  (a) no study found; (b) Chung-Li 2013 abstract only (in-sample day-of-month scan), Lucey 2001 equities only. No item added (reasons in the R289 refill note). 0 trials. No lead, no notification.
- **Observation:** seventy-six consecutive refills (R214-R289) with no item. The R219 observation (human decision on new data) stands.

## 2026-11-19 R290 (unattended)
- **State:** no `ready` backlog item; no research-batch run queued or in progress (last run 43840273851, recorded as E051). Protocol step 4 (refill).
- **Choice:** angles not yet logged: weekly SNB sight-deposit changes -> EUR/USD, and euro-area balance-of-payments release -> EUR/USD.
  (a) Kugler 2020 opened: contemporaneous, EUR/CHF and USD/CHF only; (b) no study found. No item added (reasons in the R290 refill note). 0 trials. No lead, no notification.
- **Observation:** seventy-seven consecutive refills (R214-R290) with no item. The R219 observation (human decision on new data) stands.

## 2026-11-19 R291 (unattended)
- **State:** no `ready` backlog item; no research-batch run queued or in progress (last run 43840273851, recorded as E051). Protocol step 4 (refill).
- **Choice:** angles not yet logged: US bond-market-only holidays (Columbus/Veterans Day) -> EUR/USD, and Riksbank decisions -> EUR/USD spillover.
  (a) news pages only, no study; (b) Riksbank WP 456 opened: SEK crosses only, EUR/USD a control. No item added (reasons in the R291 refill note). 0 trials. No lead, no notification.
- **Observation:** seventy-eight consecutive refills (R214-R291) with no item. The R219 observation (human decision on new data) stands.

## 2026-11-19 R292 (unattended)
- **State:** no `ready` backlog item; no research-batch run queued or in progress (last run 43840273851, recorded as E051). Protocol step 4 (refill).
- **Choice:** angles not yet logged: IMF WEO releases -> EUR/USD, and euro-area excess liquidity / TLTRO III repayments -> EUR/USD.
  (a) no study among hits; (b) ECB EB Focus 8/2024 opened: lending conditions only, no FX. No item added (reasons in the R292 refill note). 0 trials. No lead, no notification.
- **Observation:** seventy-nine consecutive refills (R214-R292) with no item. The R219 observation (human decision on new data) stands.

## 2026-11-19 R293 (unattended)
- **State:** no `ready` backlog item; no research-batch run queued or in progress (last run 43840273851, recorded as E051). Protocol step 4 (refill).
- **Choice:** angles not yet logged: European-only holidays with the US open (Good Friday / Easter Monday) -> EUR/USD, and German/French elections -> EUR/USD.
  (a) only trade press plus a QuantRocket blog that replicates the already-closed home-hours family; (b) news pages only. No item added (reasons in the R293 refill note). 0 trials. No lead, no notification.
- **Observation:** eighty consecutive refills (R214-R293) with no item. The R219 observation (human decision on new data) stands.

## 2026-11-19 R294 (unattended)
- **State:** no `ready` backlog item; no research-batch run queued or in progress (last run 43840273851, recorded as E051). Protocol step 4 (refill).
- **Choice:** angles not yet logged: Chinese PMI releases -> intraday EUR/USD, and Asian/foreign equity session returns -> later EUR/USD.
  (a) trade press only, no study; (b) Dunne-Hau-Moore 2005 contemporaneous, Cenedese et al. 2015 monthly cross-section, Phylaktis-Yamani WP = logged JEF paper. No item added (reasons in the R294 refill note). 0 trials. No lead, no notification.
- **Observation:** eighty-one consecutive refills (R214-R294) with no item. The R219 observation (human decision on new data) stands.

## 2026-11-19 R295 (unattended)
- **State:** no `ready` backlog item; no research-batch run queued or in progress (last run 43840273851, recorded as E051). Protocol step 4 (refill).
- **Choice:** angles not yet logged: aggregate US corporate earnings surprises -> later USD / EUR/USD, and US earnings-season timing -> EUR/USD.
  (a) FEDS 2024-049 opened: equity-return paper, no FX forecast; (b) no study found. No item added (reasons in the R295 refill note). 0 trials. No lead, no notification.
- **Observation:** eighty-two consecutive refills (R214-R295) with no item. The R219 observation (human decision on new data) stands.

## 2026-11-19 R296 (unattended)
- **State:** no `ready` backlog item; no research-batch run queued or in progress (last run 43840273851, recorded as E051). Protocol step 4 (refill).
- **Choice:** angles not yet logged: CLS settlement window -> intraday EUR/USD, and volatility-targeted single-pair trend following.
  (a) Hasbrouck-Levich 2019 liquidity metrics only; (b) arXiv:2510.23150 pooled CTA study. No item added (reasons in the R296 refill note). 0 trials. No lead, no notification.
- **Observation:** eighty-three consecutive refills (R214-R296) with no item. The R219 observation (human decision on new data) stands.

## 2026-11-19 R297 (unattended)
- **State:** no `ready` backlog item; no research-batch run queued or in progress (last run 43840273851, recorded as E051). Protocol step 4 (refill).
- **Choice:** angles not yet logged: LLM (GPT-4o) forecasts -> EUR/USD, and adaptive-market time-varying predictability of EUR/USD.
  (a) arXiv:2608.00761 monthly gross cross-sectional only; (b) NBER WP 14597 in-sample, daily edge negative at 5 bp. No item added (reasons in the R297 refill note). 0 trials. No lead, no notification.
- **Observation:** eighty-four consecutive refills (R214-R297) with no item. The R219 observation (human decision on new data) stands.


## 2026-11-19 R298 (unattended)
- **State:** no research-batch run queued or in progress (last run 43840273851, recorded as E051); no `ready` backlog item.
- **Decision:** refill pass (AUTONOMOUS_PROTOCOL step 4) on (a) economic surprise index -> EUR/USD and (b) real-rate / Taylor-rule differentials -> EUR/USD.
  (a) only already-logged papers and commentary; (b) Molodtsova-Papell 2011 "Phoenix" opened: quarterly MSPE predictability, no trading/cost test. No item added (reasons in the R298 refill note). 0 trials. No lead, no notification.
- **Observation:** eighty-five consecutive refills (R214-R298) with no item. The R219 observation (human decision on new data) stands.

## 2026-11-20 R299 (unattended)
- **State:** no research-batch run queued or in progress (last run 43840273851, recorded as E051); no `ready` backlog item.
- **Decision:** refill pass (AUTONOMOUS_PROTOCOL step 4) on (a) FX illiquidity / price-impact shocks -> EUR/USD and (b) sports sentiment -> EUR/USD.
  (a) only already-logged papers; (b) Edmans-García-Norli 2005 opened: equities only, no FX test. No item added (reasons in the R299 refill note). 0 trials. No lead, no notification.
- **Observation:** eighty-six consecutive refills (R214-R299) with no item. The R219 observation (human decision on new data) stands.

## 2026-11-20 R300 (unattended)
- **State:** no research-batch run queued or in progress (last run 43840273851, recorded as E051); no `ready` backlog item.
- **Decision:** refill pass (AUTONOMOUS_PROTOCOL step 4) on (a) US Thanksgiving / December holiday weeks -> EUR/USD and (b) Japanese fiscal year-end repatriation -> EUR/USD.
  (a) Russell Investments 2026 note opened: liquidity only, no direction test; (b) trade press only. No item added (reasons in the R300 refill note). 0 trials. No lead, no notification.
- **Observation:** eighty-seven consecutive refills (R214-R300) with no item. The R219 observation (human decision on new data) stands.
## 2026-11-20 R301 (unattended)
- **State:** no research-batch run queued or in progress (last run 43840273851, recorded as E051); no `ready` backlog item.
- **Decision:** refill pass (AUTONOMOUS_PROTOCOL step 4) on (a) consensus/survey FX forecasts as a signal -> EUR/USD and (b) currency-ETF flows -> EUR/USD.
  (a) Kwas-Beckmann-Rubaszek IJF 2024 abstract opened: monthly survey data not in pipeline; (b) press only. No item added (reasons in the R301 refill note). 0 trials. No lead, no notification.
- **Observation:** eighty-eight consecutive refills (R214-R301) with no item. The R219 observation (human decision on new data) stands.
## 2026-11-20 R302 (unattended)
- **State:** no research-batch run queued or in progress (last run 43840273851, recorded as E051); no `ready` backlog item.
- **Decision:** refill pass (AUTONOMOUS_PROTOCOL step 4) on (a) Fed speeches / central-bank communication -> EUR/USD and (b) Japanese public holidays -> Asian-session EUR/USD.
  (a) Sekkel-Zhang 2024 opened: CAD/USD only, contemporaneous; (b) no FX study. No item added (reasons in the R302 refill note). 0 trials. No lead, no notification.
- **Observation:** eighty-nine consecutive refills (R214-R302) with no item. The R219 observation (human decision on new data) stands.

## 2026-11-20 R303 (unattended)
- **State:** no research-batch run queued or in progress (last run 43840273851, recorded as E051); no `ready` backlog item.
- **Decision:** refill pass (AUTONOMOUS_PROTOCOL step 4) on (a) US tax dates / TGA cash drains -> USD and (b) bank quarter-end window dressing -> EUR/USD spot.
  (a) IMF WP/25/127 and Correa-Du-Liao 2021 opened: USD repo / FX-swap basis only; (b) all studies already logged. No item added (reasons in the R303 refill note). 0 trials. No lead, no notification.
- **Observation:** ninety consecutive refills (R214-R303) with no item. The R219 observation (human decision on new data) stands.
- **Housekeeping:** local `main` in this workspace held 10 stale unpushed refill commits (R243-R252) diverged from origin; left untouched, work done on a detached checkout of origin/main and pushed to main.

## 2026-11-20 R304 (unattended)
- **State:** no research-batch run queued or in progress (last run 43840273851, recorded as E051); no `ready` backlog item.
- **Decision:** refill pass (AUTONOMOUS_PROTOCOL step 4) on (a) VIX term-structure slope -> next-day EUR/USD and (b) payday / payroll dates -> USD.
  (a) only new study hit blocked (UNVERIFIED, not used); (b) no payday study, Corhay et al. 1995 opened (day-of-week settlement artefact). No item added (reasons in the R304 refill note). 0 trials. No lead, no notification.
- **Observation:** ninety-one consecutive refills (R214-R304) with no item. The R219 observation (human decision on new data) stands.
- **Housekeeping:** local `main` still diverged from origin (stale commits); left untouched, work done on a branch from origin/main and pushed to main.

## 2026-11-20 R305 (unattended)
- **State:** no research-batch run queued or in progress (last run 43840273851, recorded as E051); no `ready` backlog item.
- **Decision:** refill pass (AUTONOMOUS_PROTOCOL step 4) on (a) NGEU / EU joint-bond issuance -> EUR/USD and (b) US weekly jobless claims -> intraday EUR/USD.
  (a) Lupinu & Machura-Urbaniak 2023 opened (qualitative, no FX test); (b) trade press only. No item added (reasons in the R305 refill note). 0 trials. No lead, no notification.
- **Observation:** ninety-two consecutive refills (R214-R305) with no item. The R219 observation (human decision on new data) stands.
- **Housekeeping:** local `main` still diverged from origin (stale commits); left untouched, work done detached from origin/main and pushed to main.

## 2026-11-20 R306 (unattended)
- **State:** no research-batch run queued or in progress (last run 43840273851, recorded as E051); no `ready` backlog item.
- **Decision:** refill pass (AUTONOMOUS_PROTOCOL step 4) on (a) euro-area sovereign rating announcements -> EUR/USD and (b) Google Trends attention -> EUR/USD.
  (a) already-logged studies only; (b) Bulut 2018 abstract opened (monthly, no cost test). No item added (reasons in the R306 refill note). 0 trials. No lead, no notification.
- **Observation:** ninety-three consecutive refills (R214-R306) with no item. The R219 observation (human decision on new data) stands.
- **Housekeeping:** stale local `main` (unpushed R243-R252 commits) saved as local branch `stale-local-main`, local `main` reset to origin/main. pytest initially failed 3 tests on a missing `statsmodels` in this workspace; `pip install -e ".[dev]"` fixed it (environment only, no code change).

## 2026-11-20 R307 (unattended)
- **State:** no research-batch run queued or in progress (last run 43840273851, recorded as E051); no `ready` backlog item.
- **Decision:** refill pass (AUTONOMOUS_PROTOCOL step 4) on lagged daily Bitcoin returns -> next-day EUR/USD. Feng & Zhang (JIMF 2023) opened: EUR-specific out-of-sample result (daily DoC 51.79%, CW 2.0081), positive sign, gross only. Added B64 (dev signal test, ready) and B65 (val confirmation, blocked). 0 trials now. No lead, no notification.
- **Why B64 despite lesson R095:** the prior is a published EUR row out-of-sample, not another currency; sign fixed before data. Power note recorded: the published effect is likely below our dev detection limit.
- **Housekeeping:** local `main` had diverged again (unpushed R243-R252 duplicates); saved as local branch `stale-local-main-backup`, reset to origin/main. pytest 454 passed.

## 2026-11-20 R308 (unattended)
- **State:** no research-batch run queued or in progress (last run 43840273851, recorded as E051 in R213); B64 is the top `ready` item.
- **Decision:** AUTONOMOUS_PROTOCOL step 3: pre-register B64 as E052 (lagged daily BTC/USD return -> next-day EUR/USD, 16:00 NY hold,
  dev 2017-05-09..2020-12-31, 1 trial, B16 rule plus >= 500 dates and a 90% BTC data gate), implement `fxresearch.btc_lag` with tests
  (no-look-ahead truncation/perturbation, random walk gives no SIGNAL), add `scripts/download_dukascopy_btc.sh` (dev dates only) and
  queue it on research-batch. Decision rule fixed before any data. No val, no OOS.
- **Housekeeping:** local `main` still diverged from origin (stale backup branch exists); worked on a detached checkout of origin/main
  and pushed HEAD to main. pytest 464 passed (454 + 10 new).

## 2026-11-20 R309 (unattended)
- **State:** research-batch run 44712462069 (E052) completed success; outputs committed by github-actions[bot] (37aa727), not yet
  recorded. No run queued or in progress. Local `main` was again a stale unrelated history; backed up to local branch
  `backup-stale-main` and reset to `origin/main`.
- **Choice:** collect E052 (protocol priority 1). Applied the pre-registered B64 rule (`btc_lag.decide_b64`) exactly: data gate
  passed (0.9705 >= 0.90), n 911 >= 500; NONE (mean +2.278 > 1 pip but CI lower -0.674 < 0 and t p 0.0779 > 0.05; not WEAK since
  neither CI lower > 0 nor p < 0.05). No rule or threshold changed; the Tue-Fri descriptive split (t p 0.0462) is not tested.
- **Action:** E052 recorded; B64 `done`, B65 closed unearned (0 trials). Trials dev 262, val 9, total 271. pytest 464 passed. No lead, no notification.
- **Next run:** no `ready` item remains -> backlog refill (protocol priority 4).

## 2026-11-20 R310 (unattended)
- **State:** last research-batch run 44712462069 completed and recorded as E052; no run queued or in progress; no `ready` backlog item.
- **Choice:** backlog refill (protocol priority 4). Angles: lagged Ethereum/crypto-market returns and euro-area bank stock returns -> next-day EUR/USD (no prior entries).
- **Action:** opened Drożdż et al. 2019 (arXiv:1906.07834; descriptive, no prediction). No item added (no verified EUR/USD OOS cost evidence; Ethereum would re-test the B64 NONE line). 0 trials (dev 262, val 9, total 271). pytest 464 passed. No lead, no notification.
- **Housekeeping:** local workspace main had 50 stale unpushed commits (old R214-R252 history) diverged from origin; left untouched, this run worked on a branch from origin/main and pushed to origin main.
- **Next run:** refill again unless a ready item appears.

## 2026-11-20 R311 (unattended)
- **State:** last research-batch run 44712462069 completed and recorded as E052; no run queued or in progress; no `ready` backlog item.
- **Choice:** backlog refill (protocol priority 4). Angles: European electricity prices and daily cross-currency lagged returns -> next-day EUR/USD.
- **Action:** opened Castagneto-Gissey & Green (J. Energy Markets) abstract and re-opened EXFormer (arXiv 2512.12727v2, already logged). No item added. 0 trials (dev 262, val 9, total 271). pytest 464 passed. No lead, no notification.
- **Housekeeping:** local main fast-forwarded to origin/main (it was an ancestor).
- **Next run:** refill again unless a ready item appears.

## 2026-11-20 R312 (unattended)
- **State:** last research-batch run 44712462069 completed and recorded as E052; no run queued or in progress; no `ready` backlog item.
- **Choice:** backlog refill (protocol priority 4). Angles: €STR-SOFR overnight spread -> next-day EUR/USD and FX option expiries at the 10:00 NY cut (no prior study entries).
- **Action:** opened Bundesbank Monthly Report Jan 2026 EUR/USD drivers article (contemporaneous proxy VAR, no prediction). No item added. 0 trials (dev 262, val 9, total 271). pytest 464 passed. No lead, no notification.
- **Housekeeping:** local main still holds the stale diverged history; left untouched, worked on branch `work` from origin/main and pushed to origin main.
- **Next run:** refill again unless a ready item appears.

## 2026-11-20 R313 (unattended)
- **State:** last research-batch run 44712462069 completed and recorded as E052; no run queued or in progress; no `ready` backlog item.
- **Choice:** backlog refill (protocol priority 4). Angles: recent EUR/USD OOS predictability with costs; lagged order-flow imbalance.
- **Action:** opened Kilic FEDS 2025-089r1 and MPRA 57673; neither supports a pre-registrable EUR/USD item. No item added. 0 trials (dev 262, val 9, total 271). pytest 464 passed. No lead, no notification.
- **Observation:** R310-R313 refills added nothing; the angle space checked by keyword is largely exhausted. A human may want to re-prioritise (e.g. decide on parked OOS-only items) rather than continue hourly refills.
- **Housekeeping:** local main holds a stale diverged history (R243-R252, never on origin); left untouched, worked on branch `work-r313` from origin/main and pushed to origin main.

## 2026-11-20 R314 (unattended)
- **State:** last research-batch run 44712462069 completed and recorded as E052; no run queued or in progress; no `ready` backlog item.
- **Choice:** backlog refill (protocol priority 4). Angles: US earnings-announcement season; overnight S&P 500 futures -> EUR/USD European session.
- **Action:** two standard + one extended search; no new FX study found, all study hits already logged. No item added. 0 trials (dev 262, val 9, total 271). pytest 464 passed. No lead, no notification.
- **Observation:** fifth consecutive empty refill (R310-R314). The keyword-checked angle space is exhausted; hourly refills are now low value. A human decision (e.g. on parked OOS-only items or new data sources) would unblock more than further refills.
- **Housekeeping:** stale diverged local main (R243-R252, never on origin) saved as local branch `backup-local-main-stale`; main reset to origin/main.

## 2026-11-20 R315 (unattended)
- **State:** last research-batch run 44712462069 completed and recorded (E052); nothing queued; no `ready` backlog item -> protocol step 4 (refill).
- **Action:** two standard searches (data-snooping-adjusted technical rules; Italian election political risk). Two studies opened and logged; neither EUR/USD-specific with OOS cost evidence. No item added. 0 trials. pytest 464 passed. No lead, no notification.
- **Housekeeping:** local clone had a stale diverged main again; saved as local branch `backup-stale-main`, main reset to origin/main (no remote change).

## 2026-11-20 R316 (unattended)
- **State:** last research-batch run 44712462069 completed and recorded (E052); nothing queued; no `ready` backlog item -> protocol step 4 (refill).
- **Action:** two standard searches (UK macro release spillover; interest-rate differential / gilt yields -> EUR/USD direction). Two studies opened and logged; neither gives in-pipeline, cost-tested EUR/USD evidence. No item added. 0 trials. pytest 464 passed. No lead, no notification.
- **Housekeeping:** local clone was on a detached HEAD with a stale diverged local main; local main reset to origin/main (no remote change).

## 2026-11-20 R317 (unattended)
- **State:** last research-batch run 44712462069 completed and recorded (E052); nothing queued; no `ready` backlog item -> protocol step 4 (refill).
- **Action:** two standard searches (Japanese retail FX margin flows -> later FX returns; USD/JPY leading EUR/USD intraday). Two studies opened and logged (BoJ Review 2018-E-3 abstract; Hayo-Iwatsubo 2022); neither tests EUR/USD direction prediction. Lead-lag hits already logged. No item added. 0 trials. pytest 464 passed. No lead, no notification.
- **Housekeeping:** local clone had a stale diverged main again; worked on local branch `work` from origin/main and pushed to origin/main (no remote rewrite).

## 2026-11-20 R318 (unattended)
- **State:** last research-batch run 44712462069 completed and recorded (E052); nothing queued; no `ready` backlog item -> protocol step 4 (refill).
- **Action:** two standard searches (Frankfurt open / pre-London hour EUR/USD drift; August/summer seasonality). Hits already logged (Krohn-Mueller-Whelan family) or broker/news pages; nothing new opened or cited. No item added. 0 trials. No lead, no notification.
- pytest 464 passed.
- **Note:** the refill line has now produced no item in R310-R318 (nine passes); the evidence base for new lagged EUR/USD direction hypotheses on in-pipeline data looks saturated.

## 2026-11-20 R319 (unattended)
- **State:** last research-batch run 44712462069 completed and recorded (E052); nothing queued; no `ready` backlog item -> protocol step 4 (refill).
- **Action:** two standard searches (US Treasury futures quarterly roll -> USD/EUR/USD; ECB staff projections release -> EUR/USD). Three documents opened and logged in research/academic_studies.md (CME roll study 2018; ECB WP 2197; Ahelegbey et al. JFM 2026); none tests EUR/USD direction prediction out of sample with costs. No item added. 0 trials. pytest 464 passed. No lead, no notification.
- **Housekeeping:** local main had diverged again (stale local R243-R252 commits, never on origin); saved as local branch `backup-stale-local-main` and reset main to origin/main (no remote change).
- **Note:** ten consecutive refill passes (R310-R319) without an item; the refill line remains saturated.

## 2026-11-20 R320 (unattended)
- **State:** last research-batch run 44712462069 completed and recorded (E052); nothing queued; no `ready` backlog item -> protocol step 4 (refill).
- **Action:** two standard searches (lagged EUR/GBP / cross-rate returns -> next-day EUR/USD; CEE currency spillover -> EUR/USD). Three documents opened and logged in research/academic_studies.md (McDonald et al. arXiv 2004; Misik thesis 2026; Kočenda-Moravcová AEA 2019); none tests EUR/USD direction prediction out of sample with costs. No item added. 0 trials. pytest 464 passed. No lead, no notification.
- **Housekeeping:** local main still diverged (stale local commits); worked on a detached checkout of origin/main and left local main untouched (no remote change).
- **Note:** eleven consecutive refill passes (R310-R320) without an item; the refill line remains saturated. A human decision on new data sources or on using OOS for parked items would be needed to restart experiments.

## 2026-11-20 R321 (unattended)
- **State:** last research-batch run 44712462069 completed and recorded (E052); nothing queued; no `ready` backlog item -> protocol step 4 (refill).
- **Action:** two standard searches (BoJ Tankan release -> EUR/USD; German GfK / consumer-confidence releases -> EUR/USD). Two new documents opened and logged in research/academic_studies.md (Hashimoto-Ito NBER w15020; Kamada Keio-IES DP2025-015); both USD/JPY only, no EUR/USD direction, OOS or cost test. No item added. 0 trials. pytest 464 passed. No lead, no notification.
- **Housekeeping:** stale local main (old R243-R252 commits not on origin) saved as local branch backup-stale-main and local main reset to origin/main; no remote change.
- **Note:** twelve consecutive refill passes (R310-R321) without an item; the refill line remains saturated. A human decision on new data sources or on using OOS for parked items would be needed to restart experiments.

## 2026-11-20 R322 (unattended)
- **State:** last research-batch run 44712462069 completed and recorded (E052); nothing queued; no `ready` backlog item -> protocol step 4 (refill).
- **Action:** two standard searches (French OAT-Bund spread -> EUR/USD; FX bid-ask spread / illiquidity -> later EUR/USD returns). Three AEA papers opened and logged in research/academic_studies.md; none tests lagged liquidity -> EUR/USD direction OOS with costs. No item added. 0 trials. pytest 464 passed. No lead, no notification.
- **Housekeeping:** local main again diverged (stale R243-R252 history); work done on a branch from origin/main and pushed to main; no remote history change.
- **Note:** thirteen consecutive refill passes (R310-R322) without an item; refill line remains saturated.

## 2026-11-21 R323 (unattended)
- **State:** last research-batch run 44712462069 completed and recorded (E052); nothing queued; no `ready` backlog item -> protocol step 4 (refill).
- **Action:** two standard searches (ECB communication text tone -> later EUR/USD; abnormal quote/trading activity -> next-day EUR/USD). Four papers opened and logged in research/academic_studies.md; none tests a lagged predictor of EUR/USD direction OOS with costs on in-pipeline data. No item added. 0 trials. pytest 464 passed. No lead, no notification.
- **Housekeeping:** local main again diverged (stale R243-R252 history, saved as local branch backup/stale-local-main); main reset to origin/main; no remote history change.
- **Note:** fourteen consecutive refill passes (R310-R323) without an item; refill line remains saturated.

## 2026-11-21 R324 (unattended)
- **State:** last research-batch run 44712462069 completed and recorded (E052); nothing queued; no `ready` backlog item -> protocol step 4 (refill).
- **Action:** two standard searches (EU NGEU/SURE bond syndications -> EUR/USD; FX value-date / settlement-holiday effects -> EUR/USD). One new paper opened (EC DP 164) and logged in research/academic_studies.md; no exchange-rate test. No item added. 0 trials. pytest 464 passed. No lead, no notification.
- **Housekeeping:** local main diverged again (stale shallow-clone history); worked on a detached HEAD at origin/main and pushed HEAD:main; local main left untouched; no remote history change.
- **Note:** fifteen consecutive refill passes (R310-R324) without an item; refill line remains saturated.

## 2026-11-21 R325 (unattended)
- **State:** last research-batch run 44712462069 completed and recorded (E052); nothing queued; no `ready` backlog item -> protocol step 4 (refill).
- **Action:** two standard searches (euro-area 5y5y inflation swaps -> next-day EUR/USD; swaption implied vol / FX volatility risk premia -> later EUR/USD). Two papers opened (BIS WP 1068; Della Corte-Ramadorai-Sarno accepted manuscript) and logged in research/academic_studies.md; neither gives a pre-registrable EUR/USD direction test on in-pipeline data. No item added. 0 trials. pytest 464 passed. No lead, no notification.
- **Housekeeping:** local main still diverged (stale history); worked on a detached HEAD at origin/main and pushed HEAD:main; local main left untouched.
- **Note:** sixteen consecutive refill passes (R310-R325) without an item; refill line remains saturated.


## 2026-11-21 R328 (unattended)
- **State:** last research-batch run 44712462069 completed and recorded (E052); nothing queued; no `ready` backlog item -> protocol step 4 (refill).
- **Action:** two standard searches (Conference Board consumer confidence release -> later EUR/USD drift; US housing starts release -> later EUR/USD drift). One new paper opened (Martins-Lopes arXiv 2411.16244) and logged in research/academic_studies.md; volatility only, no direction test. No item added. 0 trials. pytest 464 passed. No lead, no notification.
- **Housekeeping:** local main still diverged (stale history); worked on branch `run` at origin/main and pushed it to main; local main left untouched.

## 2026-11-21 R329 (unattended)
- **State:** last research-batch run 44712462069 completed and recorded (E052); nothing queued; no `ready` backlog item -> protocol step 4 (refill).
- **Action:** two standard searches (Fed Chair testimony -> later EUR/USD drift; Empire State / Philly Fed surveys -> later EUR/USD drift). Two new papers opened (Gordon-Lunsford Cleveland Fed WP 23-26 + EC 2024-01; Koch-Yung Dallas Fed GMPI WP 287) and logged in research/academic_studies.md; both contemporaneous only. No item added. 0 trials. pytest 464 passed. No lead, no notification.
- **Housekeeping:** local main had unrelated stale history; renamed it to `stale-local-main-backup` (local only, not pushed) and worked on a fresh `main` tracking origin/main.

## 2026-11-21 R330 (unattended)
- **State:** last research-batch run 44712462069 completed and recorded (E052); nothing queued; no `ready` backlog item -> protocol step 4 (refill).
- **Action:** two standard searches (Chicago PMI -> later EUR/USD drift; US JOLTS -> later EUR/USD drift). No new study opened (CESifo WP 7239 fetch timed out, UNVERIFIED). No item added. 0 trials. pytest 464 passed. No lead, no notification.

## 2026-11-21 R331 (unattended)
- **State:** last research-batch run 44712462069 completed and recorded (E052); nothing queued; no `ready` backlog item -> protocol step 4 (refill).
- **Action:** two standard searches (US advance GDP -> later EUR/USD drift; S&P 500 futures overnight return -> next-session EUR/USD). Opened ECB WP 1901 (Kurov et al. 2016): futures-only pre-release drift, no FX, no post-release drift; same family as R188. No item added. 0 trials. pytest 464 passed. No lead, no notification.
- **Note:** refill passes have added no item for many consecutive runs (macro-release, calendar, cross-asset and sentiment angles are largely exhausted in this repo's logs); a human may want to review whether to widen data scope or park unattended refills. Not a pipeline failure, so no notification per protocol.

## 2026-11-21 R333 (unattended)
- **State:** last research-batch run 44712462069 completed and recorded (E052); nothing queued; no `ready` backlog item -> protocol step 4 (refill).
- **Action:** three standard searches (German factory orders / US durable goods orders -> later EUR/USD drift). Opened Evans-Speight Cardiff WP A2007/4: volatility-only, no drift/OOS/cost test. No item added. 0 trials. pytest 464 passed. No lead, no notification.

## 2026-11-21 R334 (unattended)
- **State:** last research-batch run 44712462069 completed and recorded (E052); nothing queued; no `ready` backlog item -> protocol step 4 (refill).
- **Action:** two standard searches (January / turn-of-year EUR/USD seasonality; SNB announcements -> later EUR/USD drift). Opened Girardin-Salimi Namin Econ. Modelling 2019 abstract (monthly calendar effect, OOS/costs UNVERIFIED, below power floor on dev) and JPMC Institute 2019 SNB note (EUR/CHF positioning only). No item added. 0 trials. pytest 464 passed. No lead, no notification.

## 2026-11-21 R335 (unattended)
- **State:** last research-batch run 44712462069 completed and recorded (E052); nothing queued; no `ready` backlog item -> protocol step 4 (refill). Local `main` had diverged from origin (stale commits from an older clone); reset to origin/main, old tip kept on a local `stale-local-main-*` branch, nothing pushed from it.
- **Action:** two standard searches (lagged USD/CAD return -> next-day EUR/USD; lagged Brent/commodity return -> next-day EUR/USD). Opened Bank of Canada SAN 2016-2 (CAD/USD only, contemporaneous fit, lagged regressors no better than random walk) and Passari "Commodity Currencies Revisited" draft (panel, gross only, EUR figures UNVERIFIED; same mechanism as rejected lagged-WTI test). No item added. 0 trials. pytest 464 passed. No lead, no notification.

## 2026-11-21 R336 (unattended)
- **State:** last research-batch run 44712462069 completed and recorded (E052); nothing queued; no `ready` backlog item -> protocol step 4 (refill). Local `main` again diverged from origin (stale shallow clone); worked on a detached checkout of origin/main, nothing pushed from the stale branch.
- **Action:** three standard searches (lagged Asian-session equity return -> London-session EUR/USD; Philly Fed release -> later EUR/USD drift). Every study hit was already logged in research/; remaining hits were news pages. No new source opened, no item added. 0 trials. pytest 464 passed. No lead, no notification.

## 2026-11-21 R337 (unattended)
- **State:** last research-batch run 44712462069 completed and recorded (E052); nothing queued; no `ready` backlog item -> protocol step 4 (refill). Worked on a detached checkout of origin/main (local `main` stale/diverged; not pushed).
- **Action:** two standard searches (time-varying EUR/USD-equity correlation regime -> next-day EUR/USD; G10 currency-return dispersion -> later EUR/USD). Opened Žukovič arXiv:1301.1893 (hourly, in-sample, no costs; covered family) and Grobys-Heinonen JFM 2017 abstract (dispersion forecast, not direction). No item added. 0 trials. pytest 464 passed. No lead, no notification.

## 2026-11-21 R338 (unattended)
- **State:** last research-batch run 44712462069 completed and recorded (E052); nothing queued; no `ready` backlog item -> protocol step 4 (refill). Worked on a branch checked out from origin/main (local `main` stale/diverged from an old history; left untouched, not pushed).
- **Action:** two standard searches (US weekly initial jobless claims -> later EUR/USD drift; US ISM services PMI -> later EUR/USD drift). All hits were news/broker/blog pages; none opened or cited. No item added. 0 trials. pytest 464 passed. No lead, no notification.

## 2026-11-21 R339 (unattended)
- **State:** last research-batch run 44712462069 completed and recorded (E052); nothing queued; no `ready` backlog item -> protocol step 4 (refill). Worked detached from origin/main (local `main` stale/diverged; left untouched, not pushed).
- **Action:** two standard searches (iTraxx/CDX credit-index changes -> next-day EUR/USD; German state CPI -> later EUR/USD drift). One unlogged study opened (Catillo LUISS WP: credit-index forecasting, no FX). No item added. 0 trials. pytest 464 passed. No lead, no notification.

## 2026-11-21 R340 (unattended)
- **State:** last research-batch run 44712462069 completed and recorded (E052); nothing queued; no `ready` backlog item -> protocol step 4 (refill). Worked on branch `work` from origin/main (local `main` stale/diverged; left untouched, not pushed). Workspace lacked statsmodels; reinstalled `.[dev]`, then pytest 464 passed.
- **Action:** two standard searches (equity-index rebalancing days (MSCI/FTSE) -> EUR/USD FX flows; US Treasury cash balance / FX predictability, TGA angle already R196). Two unlogged sources opened (BNY iFlow MSCI note: descriptive commentary; IMF WP/26/186: survey expectations -> CLS flows, not exchange-rate direction). No item added. 0 trials. No lead, no notification.

## 2026-11-21 R341 (unattended)
- **State:** last research-batch run 44712462069 completed and recorded (E052); nothing queued; no `ready` backlog item -> protocol step 4 (refill). Local `main` had diverged from origin again (stale history); saved it as local branch `stale-local-main` (not pushed) and reset `main` to origin/main.
- **Action:** two standard searches (US/EU DST mismatch weeks -> EUR/USD; Fed SLOOS release -> later EUR/USD drift). DST and Popović-Đurović hits already logged; SLOOS hits were news pages; CESifo WP 7288 unopenable (UNVERIFIED). No item added. 0 trials. pytest 464 passed. No lead, no notification.

## 2026-11-21 R342 (unattended)
- **State:** last research-batch run 44712462069 completed and recorded (E052); nothing queued; no `ready` backlog item -> protocol step 4 (refill). Local `main` had diverged from origin again (stale history); saved it as local branch `stale-local-main-backup` (not pushed) and reset `main` to origin/main.
- **Action:** two standard searches (Eurogroup / EU summit days -> EUR/USD; German Bund auction days -> EUR/USD). Eurogroup hits were calendar pages; opened Zimmermann (HHU Düsseldorf 2018 dissertation): no FX around Bund auctions, summit FX study in-sample, ~26 events, no OOS/cost. No item added. 0 trials. pytest 464 passed. No lead, no notification.

## 2026-11-21 R343 (unattended)
- **State:** last research-batch run 44712462069 completed and recorded (E052); nothing queued; no `ready` backlog item -> protocol step 4 (refill). Local `main` had diverged from origin again (stale history); saved it as local branch `stale-local-main-backup` (not pushed) and reset `main` to origin/main.
- **Action:** two standard searches (US Treasury auction tails -> later USD / EUR/USD; Fed ON RRP usage -> next-day EUR/USD). Auction hits already logged (BoC SWP 2025-29, NY Fed SR1188); opened FEDS 2016-023 and Alquist-Kahn-Dilts Stedman NBER draft: no FX direction test. No item added. 0 trials. pytest 464 passed. No lead, no notification.

## 2026-11-21 R344 (unattended)
- **State:** last research-batch run 44712462069 completed and recorded (E052); nothing queued; no `ready` backlog item -> protocol step 4 (refill). Local `main` had diverged from origin (stale history); saved as local branch `stale-local-main` (not pushed) and reset `main` to origin/main.
- **Action:** two standard searches (daily Trade Policy Uncertainty index -> next-day EUR/USD; FRA-OIS funding spread -> next-day EUR/USD). Opened Minneapolis Fed TPU page and Gkillas-Gupta-Vortelinos SNDE 2023: no EUR/USD direction test. FRA-OIS hits already logged. No item added. 0 trials. pytest 464 passed. No lead.

## 2026-11-21 R345 (unattended)
- **State:** last research-batch run 44712462069 completed and recorded (E052); nothing queued; no `ready` backlog item -> protocol step 4 (refill). Local clone was on a detached HEAD equal to origin/main (clean); re-attached `main` to origin/main.
- **Action:** two standard searches (weekly Eurosystem APP/PEPP purchase disclosures -> later EUR/USD; weekly ECB MRO allotment results -> later EUR/USD). Opened Dedola-Georgiadis-Gräb-Mehl 2018 (same work as ECB WP 2197, logged R319): monthly impulse responses, no lagged OOS/cost test. MRO hits were ECB operation pages only. No item added. 0 trials. pytest 464 passed. No lead, no notification.

## 2026-11-21 R346 (unattended)
- **State:** last research-batch run 44712462069 completed and recorded (E052); nothing queued; no `ready` backlog item -> protocol step 4 (refill). Local `main` had diverged from origin (stale pre-rebase R2xx commits); worked on a detached checkout of origin/main and pushed from it, leaving local `main` untouched.
- **Action:** two standard searches (Japan MoF weekly foreign-securities flows -> later EUR/USD; yield-curve slope changes -> later EUR/USD). Opened Wellmann-Trück 2016 (monthly, EUR excluded) and Gräb-Kostka (monthly, in-sample). MoF hits were release pages/commentary only. No item added. 0 trials. pytest 464 passed. No lead, no notification.

## 2026-11-22 R347 (unattended)
- **State:** last research-batch run 44712462069 completed and recorded (E052); nothing queued; no `ready` backlog item -> protocol step 4 (refill). Local `main` had unrelated (pre-rewrite) history vs origin; kept it as branch `backup-stale-main` and reset local `main` to origin/main. pytest 464 passed (after installing missing dev deps).
- **Action:** three standard searches (ECB Monetary Dialogue hearings -> later EUR/USD; ECB non-monetary-policy meeting days -> EUR/USD). Opened the Born-Horn-Moench-Mustafi EP Monetary Dialogue study (no EUR/USD test). No item added. 0 trials. pytest 464 passed. No lead, no notification.

## 2026-11-22 R348 (unattended)
- **State:** last research-batch run 44712462069 completed and recorded (E052); nothing queued; no `ready` backlog item -> protocol step 4 (refill). Local `main` again diverged from origin (stale pre-rewrite history); left untouched, worked on branch `run-r348` from origin/main and pushed to origin main.
- **Action:** two standard searches (central-bank Financial Stability Report days -> later EUR/USD; bank stress-test result releases -> later EUR/USD). Opened BoE SWP 792 (no FX test, no abnormal returns). ECB WP 2054 unfetchable (UNVERIFIED). No item added. 0 trials. pytest 464 passed. No lead, no notification.

## 2026-11-22 R349 (unattended)
- **State:** last research-batch run 44712462069 completed and recorded (E052); nothing queued; no `ready` backlog item -> protocol step 4 (refill). Local `main` again diverged from origin (stale pre-rewrite history); left untouched, worked on branch `run` from origin/main and pushed to origin main.
- **Action:** two standard searches (FOMC SEP/dot-plot meetings -> later EUR/USD; US inflation-breakeven changes -> next-day EUR/USD). Opened NY Fed SR 1204 (rates-only under-reaction to SEP surprises, no FX test). No item added. 0 trials. No lead, no notification.
- **Observation for the human (not a notification):** refill passes have added no item since R308; the backlog's admission bar (published lagged EUR/USD direction evidence + OOS cost test + power floor) appears exhausted. A human decision on new data sources or a looser admission bar for dev-only tests would be needed to restart experiments.

## 2026-11-22 R350 (unattended)
- **State:** last research-batch run 44712462069 completed and recorded (E052); nothing queued; no `ready` backlog item -> protocol step 4 (refill). Local `main` still diverged from origin (stale history); left untouched, worked on branch `run` from origin/main and pushed to origin main.
- **Action:** two standard searches (seasonal affective disorder / daylight seasonality -> EUR/USD; sports / national-mood events -> later EUR/USD). Opened Arabadjis-Melvin-Savage-Velis (Ann. Oper. Res. 2025, abstract only) and Ehrmann-Jansen BoC WP 2014-2. No item added. 0 trials. No lead, no notification.
- **Observation for the human (not a notification):** same as R349: the admission bar appears exhausted; the SAD paper's full text (paywalled) would be needed to pre-register a daylight-season test.

## 2026-11-22 R351 (unattended)
- **State:** last research-batch run 44712462069 completed and recorded (E052); nothing queued; no `ready` backlog item -> protocol step 4 (refill). Local `main` still diverged from origin (stale history); left untouched, worked on branch `run-r351` from origin/main and pushed to origin main.
- **Action:** two standard searches (Jewish High Holy Days -> EUR/USD; euro-area partial / cross-market holidays -> EUR/USD). Opened Frieder-Subrahmanyam (FAJ WP 2002) and Batrinca-Hesse-Treleaven (IJFE 2018). No item added. 0 trials. No lead, no notification.
- **Observation for the human (not a notification):** same as R349/R350: the admission bar appears exhausted; refill passes keep adding nothing.

## 2026-11-22 R352 (unattended)
- **State:** last research-batch run 44712462069 completed and recorded (E052); nothing queued; no `ready` backlog item -> protocol step 4 (refill).
- **Action:** two standard searches (euro-area/US PMI differential -> EUR/USD; volatility-regime intraday autocorrelation -> EUR/USD). Opened Hayes (IHS Markit 2021), Pan (S&P Global MI 2025), Baldovin et al. (arXiv:1202.2447). No item added. 0 trials. No lead, no notification.
- **Observation for the human (not a notification):** same as R349-R351: refill passes keep adding nothing; the admission bar appears exhausted.

## 2026-11-22 R353 (unattended)
- **State:** last research-batch run 44712462069 completed and recorded (E052); nothing queued; no `ready` backlog item -> protocol step 4 (refill). pytest 464 passed.
- **Action:** two standard searches (Asian-session currency / dollar-factor returns -> later European-session EUR/USD; Australian / Asian equity session return -> later EUR/USD). Every relevant hit (Krohn-Mueller-Whelan family incl. BoC SWP 2021-48 and AEA drafts, Caporin-Shahzad, Batten-Ellis-Hogan arXiv math/0412344) was already logged in research/academic_studies.md; nothing new opened. No item added. 0 trials. No lead, no notification.
- **Observation for the human (not a notification):** same as R349-R352: refill searches now return only already-logged sources; the admission bar appears exhausted and hourly refill passes are not producing items.

## 2026-11-22 R354 (unattended)
- **State:** last research-batch run 44712462069 completed and recorded (E052); nothing queued; no `ready` backlog item -> protocol step 4 (refill). pytest 464 passed.
- **Action:** two standard searches (order-flow / quote imbalance -> short-horizon EUR/USD; Diwali / Indian festival calendar -> EUR/USD). One new source opened (Bieganowski-Slepaczuk arXiv:2602.00776, crypto, no FX). No item added (see R354 refill note in research/backlog.md).
- **Observation for the human (not a notification):** same as R349-R353: refill passes are not producing admissible items.

## 2026-11-22 R355 (unattended)
- **State:** last research-batch run 44712462069 completed and recorded (E052); nothing queued; no `ready` backlog item -> protocol step 4 (refill). pytest 464 passed.
- **Action:** two standard searches (news-based sentiment index -> next-day EUR/USD; Japan Obon holiday week -> EUR/USD). No new source verified (BNN Bloomberg page fetched without article body: UNVERIFIED). No item added (see R355 refill note in research/backlog.md).
- **Observation for the human (not a notification):** same as R349-R354: refill passes are not producing admissible items.

## 2026-11-22 R356 (unattended)
- **State:** last research-batch run 44712462069 completed and recorded (E052); nothing queued; no `ready` backlog item -> protocol step 4 (refill). pytest 464 passed.
- **Action:** two standard searches (CNN Fear & Greed / equity sentiment -> EUR/USD; rating downgrades -> EUR/USD). Three sources opened and logged; none admissible. No item added (see R356 refill note in research/backlog.md).
- **Observation for the human (not a notification):** same as R349-R355: refill passes are not producing admissible items.

## 2026-11-22 R357 (unattended)
- **State:** last research-batch run 44712462069 completed and recorded (E052); nothing queued; no `ready` backlog item -> protocol step 4 (refill). Local `main` was stale/diverged; reset to origin/main (no unpushed work of value lost: detached HEAD already matched origin). pytest 464 passed.
- **Action:** two standard searches (LBMA gold auction -> EUR/USD; stop-hunt / prior-day high-low sweep -> EUR/USD). One new source (Donati & Jung CBS thesis, abstract) logged; none admissible. No item added (see R357 refill note in research/backlog.md).
- **Observation for the human (not a notification):** same as R349-R356: refill passes are not producing admissible items.

## 2026-11-22 R358 (unattended)
- **State:** last research-batch run 44712462069 completed and recorded (E052); nothing queued; no `ready` backlog item -> protocol step 4 (refill). Local `main` was again stale/diverged from origin; worked on a fresh branch from origin/main and pushed to main (local stale branch left untouched). pytest 464 passed.
- **Action:** two standard searches (Scandinavian-cross lagged returns -> EUR/USD; Frankfurt pre-open hour drift). No new admissible source; no item added (see R358 refill note in research/backlog.md).
- **Observation for the human (not a notification):** same as R349-R357: refill passes are not producing admissible items.

## 2026-11-22 R359 (unattended)
- **State:** last research-batch run 44712462069 completed and recorded (E052); nothing queued; no `ready` backlog item -> protocol step 4 (refill). Local `main` was stale/diverged from origin (old R243-R252 commits); reset local main to origin/main (old commits remain in reflog). pytest 464 passed.
- **Action:** two standard searches (Hurst-exponent regime -> daily EUR/USD; realized skewness -> next-day EUR/USD). One new source opened (Zhang-Feng-Wei QF 2025, abstract only); no admissible item (see R359 refill note in research/backlog.md).
- **Observation for the human (not a notification):** same as R349-R358: refill passes are not producing admissible items.

## 2026-11-22 R360 (unattended)
- **State:** last research-batch run 44712462069 completed and recorded (E052); nothing queued; no `ready` backlog item -> protocol step 4 (refill). Local `main` branch was again the old diverged R243-R252 line; worked on a detached checkout of origin/main (local branch left untouched). pytest 464 passed.
- **Action:** two standard searches (EUR/USD pairs/cointegration mean reversion; Asian-session Treasury-yield change -> European-session EUR/USD). One new source opened (Goudvis 2020 thesis); no admissible item (see R360 refill note in research/backlog.md).
- **Observation for the human (not a notification):** same as R349-R359: refill passes are not producing admissible items.

## 2026-11-22 R361 (unattended)
- **State:** last research-batch run 44712462069 completed and recorded (E052); nothing queued; no `ready` backlog item -> protocol step 4 (refill). Local `main` was again the old diverged R243-R252 line; worked on a new local branch from origin/main (old branch left untouched). pytest 464 passed.
- **Action:** two standard searches (non-G2 central-bank announcements -> EUR/USD drift; recent EUR/USD intraday predictability papers with OOS/costs). Two new sources opened (Ghazei 2025; BIS WP 626 abstract); no admissible item (see R361 refill note in research/backlog.md).
- **Observation for the human (not a notification):** same as R349-R360: refill passes are not producing admissible items.

## 2026-11-22 R362 (unattended)
- **State:** last research-batch run 44712462069 completed and recorded (E052); nothing queued; no `ready` backlog item -> protocol step 4 (refill). Local clone was on a detached HEAD; reset local `main` to origin/main. pytest 464 passed (after installing missing dev deps).
- **Action:** two standard searches (US Treasury FX report -> EUR/USD; ECB accounts/communication -> later EUR/USD drift). One new source opened (Istrefi-Odendahl-Sestieri, BdF WP 859 / BdE DT 2431); no admissible item (see R362 refill note in research/backlog.md).
- **Observation for the human (not a notification):** same as R349-R361: refill passes are not producing admissible items; the keyword space of single-event EUR/USD drift angles appears exhausted.

## 2026-11-22 R363 (unattended)
- **State:** last research-batch run 44712462069 completed and recorded (E052); nothing queued; no `ready` backlog item -> protocol step 4 (refill). Local `main` had stale unpushed commits from an old clone (not on origin); reset local `main` to origin/main (nothing upstream rewritten). pytest 464 passed.
- **Action:** two standard searches (CSI 300 Asian-session return -> European-session EUR/USD; Bund-Treasury 10y spread change -> next-day EUR/USD). Three new sources opened (Zhang NYU Shanghai 2025; Cuestas-Tang SERPS 2015024; Kim-Ochoa FEDS 2021-001); no admissible item (see R363 refill note in research/backlog.md).
- **Observation for the human (not a notification):** same as R349-R362: refill passes are not producing admissible items; the keyword space of single-event EUR/USD drift angles appears exhausted.

## 2026-11-22 R364 (unattended)
- **State:** last research-batch run 44712462069 completed and recorded (E052); nothing queued; no `ready` backlog item -> protocol step 4 (refill). Worked on a detached HEAD at origin/main (local `main` in this workspace holds stale unpushed commits from an old clone; left untouched). pytest 464 passed.
- **Action:** two standard searches (equity downside-risk / momentum spillover -> next-period EUR/USD; KOSPI/KRW Asian-session return -> European-session EUR/USD). One new source opened (Dobrynskaya LSE thesis 2014); no admissible item (see R364 refill note in research/backlog.md).
- **Observation for the human (not a notification):** same as R349-R363: refill passes are not producing admissible items.

## 2026-11-22 R365 (unattended)
- **State:** last research-batch run 44712462069 completed and recorded (E052); nothing queued; no `ready` backlog item -> protocol step 4 (refill). Local `main` in this workspace was reset to origin/main (its stale unpushed R243-R252 commits from an old clone kept on local branch `stale-local-main`, not pushed). pytest 464 passed.
- **Action:** two standard searches (VIX expiration days -> EUR/USD; US earnings season -> EUR/USD). Two new sources opened (CXO Advisory 2015; Lombardi 2017); no admissible item (see R365 refill note in research/backlog.md).
- **Observation for the human (not a notification):** same as R349-R364: refill passes are not producing admissible items.

## 2026-11-22 R366 (unattended)
- **State:** last research-batch run 44712462069 completed and recorded (E052); nothing queued; no `ready` backlog item -> protocol step 4 (refill). Worked on detached origin/main (local `main` branch in this workspace is a stale divergent clone; left untouched).
- **Action:** two standard searches (GDPNow nowcast revisions -> EUR/USD; EIA crude-inventory release -> EUR/USD). Two new sources opened (RBA RDP 2025-09; BoC SWP 2020-8); no admissible item (see R366 refill note in research/backlog.md).
- **Observation for the human (not a notification):** same as R349-R365: refill passes are not producing admissible items.

## 2026-11-22 R367 (unattended)
- **State:** last research-batch run 44712462069 completed and recorded (E052); nothing queued; no `ready` backlog item -> protocol step 4 (refill). Worked on detached origin/main (local `main` branch in this workspace is a stale divergent clone; left untouched).
- **Action:** two standard searches (iron ore -> EUR/USD; container/shipping freight -> EUR/USD). One new source opened (Okudan Soytürk-Açık 2024); no admissible item (see R367 refill note in research/backlog.md).
- **Observation for the human (not a notification):** same as R349-R366: refill passes are not producing admissible items.

## 2026-11-22 R368 (unattended)
- **State:** last research-batch run 44712462069 completed and recorded (E052); nothing queued; no `ready` backlog item -> protocol step 4 (refill). Worked on branch `run-r368` from origin/main (local `main` in this workspace is a stale divergent clone; left untouched).
- **Action:** two standard searches (wheat/grain prices -> EUR/USD; Wednesday triple-rollover day -> EUR/USD). One new source opened (Crespo Cuaresma et al. 2021); no admissible item (see R368 refill note in research/backlog.md).
- **Observation for the human (not a notification):** same as R349-R367: refill passes are not producing admissible items.

## 2026-11-22 R369 (unattended)
- **State:** last research-batch run 44712462069 completed and recorded (E052); nothing queued; no `ready` backlog item -> protocol step 4 (refill). Local `main` was a stale divergent clone; reset to origin/main (old tip kept as local branch `backup-stale-main`, not pushed).
- **Action:** two standard searches (US tax payment dates -> EUR/USD; daily EUR/USD time-series momentum with OOS/costs). One new source opened (ECB OP 228); no admissible item (see R369 refill note in research/backlog.md).
- **Observation for the human (not a notification):** same as R349-R368: refill passes are not producing admissible items.

## 2026-11-22 R370 (unattended)
- **State:** last research-batch run 44712462069 completed and recorded (E052); nothing queued; no `ready` backlog item -> protocol step 4 (refill). Worked on branch `run-main` tracking origin/main (local `main` in this workspace is a stale divergent clone; left untouched).
- **Action:** two standard searches (US Treasury 3pm/4pm close concentration -> late-NY EUR/USD; presidential social-media posts -> EUR/USD). Two sources opened (Dyer-Fleming-Shachar LSE 2026; Filippou et al. JIMF 2025 abstract); no admissible item (see R370 refill note in research/backlog.md).
- **Observation for the human (not a notification):** same as R349-R369: refill passes are not producing admissible items.

## 2026-11-23 R371 (unattended)
- **State:** last research-batch run 44712462069 completed and recorded (E052); nothing queued; no `ready` backlog item -> protocol step 4 (refill). Worked on a run branch tracking origin/main (local `main` in this workspace is a stale divergent clone; left untouched).
- **Action:** two standard searches (Sydney/Wellington Sunday open -> EUR/USD; extreme intraday moves -> reversal). Two sources opened (Zawadowski et al. 2004; Rif-Utz 2021); no admissible item (see R371 refill note in research/backlog.md).
- **Observation for the human (not a notification):** same as R349-R370: refill passes are not producing admissible items.

## 2026-11-23 R372 (unattended)
- **State:** last research-batch run 44712462069 completed and recorded (E052); nothing queued; no `ready` backlog item -> protocol step 4 (refill). Worked on a run branch tracking origin/main (local `main` in this workspace is a stale divergent clone; left untouched).
- **Action:** two standard searches (ECB forward guidance / press conference -> EUR/USD drift; HF order imbalance -> EUR/USD direction). Two sources opened (Altavilla et al. ECB WP 2281; Duarte NOVA SBE 2025); no admissible item (see R372 refill note in research/backlog.md).
- **Observation for the human (not a notification):** same as R349-R371: refill passes are not producing admissible items.

## 2026-11-23 R373 (unattended)
- **State:** last research-batch run 44712462069 completed and recorded (E052); nothing queued; no `ready` backlog item -> protocol step 4 (refill). Local `main` was behind a shallow clone; unshallowed and fast-forwarded to origin/main.
- **Action:** two standard searches (close location value -> next-day EUR/USD; range-based FX signals with OOS/costs). Two sources opened (Caporin et al. Padova WP 136; Hsu-Taylor-Wang primary text); no admissible item (see R373 refill note in research/backlog.md).
- **Observation for the human (not a notification):** same as R349-R372: refill passes are not producing admissible items.

## 2026-11-23 R374 (unattended)
- **State:** last research-batch run 44712462069 completed and recorded (E052); nothing queued; no `ready` backlog item -> protocol step 4 (refill). Workspace was on a detached HEAD at origin/main (local `main` is a stale divergent clone; left untouched).
- **Action:** two standard searches (FOMC SEP/dot-plot meetings -> EUR/USD drift; Riksbank/Norges/SNB spillovers -> EUR/USD). Three sources opened (Norges Bank WP 9/2018; SNB WP 2020-18 abstract; Hager-Nitschka SJES 2023); no admissible item (see R374 refill note in research/backlog.md).
- **Observation for the human (not a notification):** same as R349-R373: refill passes are not producing admissible items.

## 2026-11-23 R375 (unattended)
- **State:** last research-batch run 44712462069 completed and recorded (E052); nothing queued; no `ready` backlog item -> protocol step 4 (refill). Local `main` is a stale divergent clone (left untouched); worked on a branch from origin/main.
- **Action:** two standard searches (global bond-index month-end rebalancing -> EUR/USD; Eurex Bund-futures roll window -> EUR/USD). Two sources opened (BIS WP 1210 abstract; Eurex June-2023 roll analysis); no admissible item (see R375 refill note in research/backlog.md).
- **Observation for the human (not a notification):** same as R349-R374: refill passes are not producing admissible items.

## 2026-11-23 R376 (unattended)
- **State:** last research-batch run 44712462069 completed and recorded (E052); nothing queued; no `ready` backlog item -> protocol step 4 (refill). Local `main` is still a stale divergent clone (left untouched); worked on a branch from origin/main.
- **Action:** two standard searches (US money-market-fund flows -> EUR/USD; leverage-ratio quarter-end window dressing -> EUR/USD spot). One new source opened (Kloks-Mattille-Ranaldo 2024); no admissible item (see R376 refill note in research/backlog.md).
- **Observation for the human (not a notification):** same as R349-R375: refill passes are not producing admissible items.

## 2026-11-23 R377 (unattended)
- **State:** last research-batch run 44712462069 completed and recorded (E052); nothing queued; no `ready` backlog item -> protocol step 4 (refill). Local `main` is still a stale divergent clone (left untouched); worked on a branch from origin/main.
- **Action:** two standard searches (abnormal FX volume -> next-day EUR/USD; euro-area sovereign bond auctions -> EUR/USD). Two sources opened; no admissible item (see R377 refill note in research/backlog.md).
- **Observation for the human (not a notification):** same as R349-R376: refill passes are not producing admissible items.

## 2026-11-23 R378 (unattended)
- **State:** last research-batch run 44712462069 completed and recorded (E052); nothing queued; no `ready` backlog item -> protocol step 4 (refill). Local `main` was a stale divergent clone; reset local `main` to origin/main (stale commits R243-R252 were superseded on origin).
- **Action:** two standard searches (EM currency stress contagion -> next-day EUR/USD; global FX volatility innovations -> next-day EUR/USD). Two new sources opened (DNB WP 373; CEPR DP8291 abstract); no admissible item (see R378 refill note in research/backlog.md).
- **Observation for the human (not a notification):** same as R349-R377: refill passes are not producing admissible items.

## 2026-11-23 R379 (unattended)
- **State:** last research-batch run 44712462069 completed and recorded (E052); nothing queued; no `ready` backlog item -> protocol step 4 (refill). Local clone `main` was stale and divergent; worked on a branch from origin/main and pushed to main (no history rewritten).
- **Action:** two standard searches (Japanese life-insurer semiannual hedge/investment plans -> EUR/USD; sovereign-wealth-fund / institutional rebalancing -> later EUR/USD). Two new sources opened (Chen 2024 Econ. Letters abstract; ECB WP 2931); no admissible item (see R379 refill note in research/backlog.md).
- **Observation for the human (not a notification):** same as R349-R378: refill passes are not producing admissible items.

## 2026-11-23 R381 (unattended)
- **State:** last research-batch run 44712462069 completed and recorded (E052); nothing queued; no `ready` backlog item -> protocol step 4 (refill). Local clone `main` was stale and divergent again; reset local `main` to origin/main (old local commits kept on local branch `stale-local-main`, not pushed).
- **Action:** two standard searches (HMM regime filters for EUR/USD direction; Kalman-filter trend extraction for intraday EUR/USD). No new admissible source: EUR/USD hits already logged, others equity/vendor; no admissible item (see R381 refill note in research/backlog.md).
- **Observation for the human (not a notification):** same as R349-R380: refill passes are not producing admissible items.

## 2026-11-23 R382 (unattended)
- **State:** last research-batch run 44712462069 completed and recorded (E052); nothing queued; no `ready` backlog item -> protocol step 4 (refill). Local clone `main` was stale and divergent again; worked from a detached checkout of origin/main and pushed to main (no history rewritten, local branch left untouched).
- **Action:** two standard searches (NR4/NR7 narrow-range breakout on EUR/USD; previous-day high/low / rolling support-resistance levels). One new source opened (Chung-Bellotti arXiv 2101.07410: in-sample bounce statistics, no costs/OOS); no admissible item (see R382 refill note in research/backlog.md).
- **Observation for the human (not a notification):** same as R349-R381: refill passes are not producing admissible items.

## 2026-11-23 R383 (unattended)
- **State:** last research-batch run 44712462069 completed and recorded (E052); nothing queued; no `ready` backlog item -> protocol step 4 (refill). Local `main` still stale/divergent; worked from a detached checkout of origin/main and pushed to main (no history rewritten).
- **Action:** two standard searches (absorption ratio / systemic-risk measures -> EUR/USD; Wednesday triple-rollover spot effect). One new source opened (Petric 2025 CFA blog: opinion piece, no study); no admissible item (see R383 refill note in research/backlog.md).
- **Observation for the human (not a notification):** same as R349-R382: refill passes are not producing admissible items.

## 2026-11-23 R384 (unattended)
- **State:** last research-batch run 44712462069 completed and recorded (E052); nothing queued; no `ready` backlog item -> protocol step 4 (refill). Local `main` still stale/divergent; worked from a detached checkout of origin/main and pushed to main (no history rewritten).
- **Action:** two standard searches (MSCI / bond-index rebalancing -> EUR/USD; Russell reconstitution -> EUR/USD). One new source opened (Pandolfi-Williams CSEF WP 487: EM currencies only); no admissible item (see R384 refill note in research/backlog.md).
- **Observation for the human (not a notification):** same as R349-R383: refill passes are not producing admissible items.

## 2026-11-23 R385 (unattended)
- **State:** last research-batch run 44712462069 completed and recorded (E052); nothing queued; no `ready` backlog item -> protocol step 4 (refill). Stale divergent local `main` kept as local branch `backup/stale-local-main`; local `main` reset to track origin/main (no remote history rewritten).
- **Action:** two standard searches (TWAP / FX execution-algorithm flows -> intraday EUR/USD; ECB minimum-reserve maintenance-period end -> EUR/USD). One new source opened (Hao et al. arXiv 2610.31141: equities only); no admissible item (see R385 refill note in research/backlog.md).
- **Observation for the human (not a notification):** same as R349-R384: refill passes are not producing admissible items.

## 2026-11-23 R387 (unattended)
- **State:** last research-batch run 44712462069 completed and recorded (E052); nothing queued; no `ready` backlog item -> protocol step 4 (refill). Local `main` was stale and divergent again; work done on a branch from origin/main (no history rewritten, stale local commits untouched).
- **Action:** two standard searches (transfer entropy -> EUR/USD; CME euro FX futures leading spot). Two sources opened (FRBNY SR262, JFM 2009 abstract): spot leads; no admissible item (see R387 refill note).
- **Observation for the human (not a notification):** same as R349-R386: refill passes are not producing admissible items.

## 2026-11-23 R388 (unattended)
- **State:** last research-batch run 44712462069 completed and recorded (E052); nothing queued; no `ready` backlog item -> protocol step 4 (refill). Local checkout was a detached HEAD; reset local `main` to origin/main before working (no remote history rewritten).
- **Why these angles:** copper-to-gold ratio and option volume / put-call ratio had no entry in research/ or knowledge/.
- **Action:** two standard searches; two sources opened (BoE SWP 964 "FX option volume"; Oort 2020 Erasmus thesis). No admissible item (see R388 refill note).
- **Observation for the human (not a notification):** same as R349-R387: refill passes are not producing admissible items. BoE SWP 964 would need an option-volume data source the repo lacks.

## 2026-11-23 R389 (unattended)
- **State:** last research-batch run 44712462069 completed and recorded (E052); nothing queued; no `ready` backlog item -> protocol step 4 (refill). Worked on a detached checkout of origin/main (local `main` has diverged from origin; left untouched).
- **Why these angles:** "sovereign wealth" and "petrodollar" had no entry in research/ or knowledge/.
- **Action:** two standard searches; no admissible source (see R389 refill note).
- **Observation for the human (not a notification):** same as R349-R388: refill passes are not producing admissible items; the keyword space is effectively exhausted. A human decision (new data source, relaxed refill criteria via SPEC section 11, or pausing the schedule) would be needed to make progress.

## 2026-11-23 R390 (unattended)
- **State:** last research-batch run 44712462069 completed and recorded (E052); nothing queued; no `ready` backlog item -> protocol step 4 (refill). Local `main` was stale/divergent; saved as local branch `stale-local-main` and reset local `main` to origin/main (no remote history rewritten).
- **Why these angles:** "treasury auction" and "beige book" had no keyword entry in research/ or knowledge/.
- **Action:** two standard searches; all academic hits already logged (see R390 refill note). No admissible item.
- **Observation for the human (not a notification):** same as R349-R389: refill passes are not producing admissible items; keyword space effectively exhausted. A human decision (new data source, relaxed refill criteria via SPEC section 11, or pausing the schedule) is needed to make progress.

## 2026-11-23 R391 (unattended)
- **State:** last research-batch run 44712462069 completed and recorded (E052); nothing queued; no `ready` backlog item -> protocol step 4 (refill).
- **Why these angles:** "US equity overnight" had no keyword entry; Japanese fiscal-year-end repatriation not logged as a study.
- **Action:** two standard searches; one new record opened (equities only); no admissible item (see R391 refill note).
- **Observation for the human (not a notification):** same as R349-R390: refill passes are not producing admissible items; keyword space effectively exhausted. A human decision (new data source, relaxed refill criteria via SPEC section 11, or pausing the schedule) is needed to make progress.

## 2026-11-23 R392 (unattended)
- **State:** last research-batch run 44712462069 completed and recorded (E052); nothing queued; no `ready` backlog item -> protocol step 4 (refill).
- **Why these angles:** "gradient boost" and "deep learning" had no keyword entry in the backlog; Hawkes processes only lightly covered.
- **Action:** two standard searches; four new sources opened (two with EUR/USD); no admissible item (see R392 refill note).
- **Observation for the human (not a notification):** same as R349-R391: refill passes are not producing admissible items; keyword space effectively exhausted. A human decision (new data source, relaxed refill criteria via SPEC section 11, or pausing the schedule) is needed to make progress.

## 2026-11-23 R393 (unattended)
- **Why these angles:** "G20" had no keyword entry in the backlog; FX implied-vol term structure only lightly covered.
- **Action:** two standard searches; one new source opened (Lo Duca-Stracca JIMF 2015); no admissible item (see R393 refill note).
- **Observation for the human (not a notification):** same as R349-R392: refill passes are not producing admissible items. A human decision (new data source, relaxed refill criteria via SPEC section 11, or pausing the schedule) is needed to make progress.

## 2026-11-23 R394 (unattended)
- **Why these angles:** "daylight saving" had a single keyword mention; daily geopolitical-risk index sources beyond Iyke et al. not yet checked.
- **Action:** two standard searches; two new sources opened (Dodd et al. IREA WP 2022/04, BIS WP 1348 landing page); no admissible item (see R394 refill note).
- **Observation for the human (not a notification):** same as R349-R393: refill passes are not producing admissible items. A human decision (new data source, relaxed refill criteria via SPEC section 11, or pausing the schedule) is needed to make progress.

## 2026-11-24 R395 (unattended)
- **Why these angles:** "Almeida-Goodhart-Payne" and the post-ECB drift poster had no entry; T+1 settlement only touched in passing.
- **Action:** three standard searches; two new sources opened (LSE FMG DP258, AFA 2023 Valentin poster); no admissible item (see R395 refill note).
- **Observation for the human (not a notification):** same as R349-R394: refill passes are not producing admissible items. A human decision (new data source, relaxed refill criteria via SPEC section 11, or pausing the schedule) is needed to make progress.

## 2026-11-24 R396 (unattended)
- **State:** no `ready` backlog item; no research-batch run queued/in progress; last run 44712462069 already recorded as E052. Protocol step 4 (refill).
- **Why these angles:** "Roodbar" had no entry; European equity open -> EUR/USD and Treasury refunding only touched in passing.
- **Action:** two standard searches; one new source opened (Roodbar Newcastle PhD 2018, partial); no admissible item (see R396 refill note).
- **Observation for the human (not a notification):** same as R349-R395: refill passes are not producing admissible items. A human decision (new data source such as the ECB meeting calendar, relaxed refill criteria via SPEC section 11, or pausing the schedule) is needed to make progress.

## 2026-11-24 R397 (unattended)
- **State:** no `ready` backlog item; no research-batch run queued/in progress; last run 44712462069 already recorded as E052. Protocol step 4 (refill).
- **Why these angles:** "reverse Yankee" and corporate bond issuance had no entry; credit spreads only touched in passing.
- **Action:** two standard searches; two new sources opened (ECB reverse-Yankee box 2025, Časta CNB WP 7/2022), one already-logged source re-opened; no admissible item (see R397 refill note).
- **Observation for the human (not a notification):** same as R349-R396: refill passes are not producing admissible items. A human decision (new data source, relaxed refill criteria via SPEC section 11, or pausing the schedule) is needed to make progress.

## 2026-11-24 R398 (unattended)
- **State:** no `ready` backlog item; no research-batch run queued/in progress; last run 44712462069 already recorded as E052. Protocol step 4 (refill).
- **Why these angles:** "flash HICP" and German state CPI had backlog mentions but no logged study.
- **Action:** three standard searches; no new source could be opened (CEQURA WP8 fetch-permission timeout again; other hits news pages); no admissible item (see R398 refill note).
- **Observation for the human (not a notification):** same as R349-R397: refill passes are not producing admissible items. A human decision (new data source, relaxed refill criteria via SPEC section 11, or pausing the schedule) is needed to make progress.

## 2026-11-24 R399 (unattended)
- **State:** no `ready` backlog item; no research-batch run queued/in progress; last run 44712462069 already recorded as E052. Protocol step 4 (refill).
- **Why these angles:** US jobless claims and ISM had no logged scholarly study.
- **Action:** two standard searches; two abstracts opened (logged); no admissible item (see R399 refill note).
- **Observation for the human (not a notification):** same as R349-R398: refill passes are not producing admissible items. A human decision (new data source, relaxed refill criteria via SPEC section 11, or pausing the schedule) is needed to make progress.

## 2026-11-24 R400 (unattended)
- **State:** no `ready` backlog item; no research-batch run queued/in progress; last run 44712462069 already recorded as E052. Protocol step 4 (refill).
- **Why these angles:** US Treasury buybacks had no entry; daily policy-expectation changes -> next-day EUR/USD had no logged FX study.
- **Action:** two standard searches; two papers opened (logged); no admissible item (see R400 refill note).
- **Observation for the human (not a notification):** same as R349-R399: refill passes are not producing admissible items. A human decision (new data source, relaxed refill criteria via SPEC section 11, or pausing the schedule) is needed to make progress.

## 2026-11-24 R401 (unattended)
- **State:** no `ready` backlog item; no research-batch run queued/in progress; last run 44712462069 already recorded as E052. Protocol step 4 (refill).
- **Why these angles:** "volatility risk premium" had no study entry; overnight equity-futures -> intraday EUR/USD lead-lag had only incidental mentions.
- **Action:** two standard searches; all relevant hits already logged; no admissible item (see R401 refill note).
- **Observation for the human (not a notification):** same as R349-R400: refill passes are not producing admissible items. A human decision (new data source, relaxed refill criteria via SPEC section 11, or pausing the schedule) is needed to make progress.

## 2026-11-24 R402 (unattended)
- **State:** no `ready` backlog item; no research-batch run queued/in progress; last run 44712462069 already recorded as E052. Protocol step 4 (refill).
- **Why these angles:** "JGB" had no entry anywhere in research/, knowledge/ or the backlog; Euribor-futures rate changes had only one incidental backlog mention.
- **Action:** two standard searches; three sources opened, none links the angle to later EUR/USD returns; no admissible item (see R402 refill note).
- **Observation for the human (not a notification):** same as R349-R401: refill passes are not producing admissible items. A human decision (new data source, relaxed refill criteria via SPEC section 11, or pausing the schedule) is needed to make progress.

## 2026-11-24 R403 (unattended)
- **State:** no `ready` backlog item; no research-batch run queued/in progress; last run 44712462069 already recorded as E052. Protocol step 4 (refill).
- **Why these angles:** low-count keywords (Japanese holidays, Thanksgiving) that might still hold a testable calendar effect.
- **Action:** two standard searches; only already-logged or broker sources; both angles had been closed by earlier passes; no admissible item (see R403 refill note).
- **Observation for the human (not a notification):** same as R349-R402: refill passes are not producing admissible items; nearly every candidate keyword is already covered. A human decision (new data source, relaxed refill criteria via SPEC section 11, or pausing the schedule) is needed to make progress.

## 2026-11-24 R405 (unattended)
- **State:** no `ready` backlog item; no research-batch run queued/in progress (latest run 44712462069 completed, already recorded as E052). Protocol step 4 (refill).
- **Why these angles:** "Cboe SKEW"/"tail risk" and "Libor-OIS" had no entry in research/, knowledge/ or the backlog.
- **Action:** two standard searches; two new sources opened (Hambuckers-Ulm later version, HKMA WP 11/2009); neither yields an admissible item (see R405 refill note).
- **Observation for the human (not a notification):** same as R349-R404: refill passes are not producing admissible items. A human decision (new data source, relaxed refill criteria via SPEC section 11, or pausing the schedule) is needed to make progress.

## 2026-11-24 R406 (unattended)
- **State:** no `ready` backlog item; no research-batch run queued/in progress (latest run 44712462069 completed, already recorded as E052). Protocol step 4 (refill).
- **Why these angles:** "quote intensity" and "moving-average distance"/"price-to-high" had no entry in research/, knowledge/ or the backlog.
- **Action:** two standard searches; two new sources opened (Ghanem et al. 2024, Vlasiuk-Smirnov 2025); neither yields an admissible item (see R406 refill note).
- **Observation for the human (not a notification):** same as R349-R405: refill passes are not producing admissible items. A human decision (new data source, relaxed refill criteria via SPEC section 11, or pausing the schedule) is needed to make progress.

## 2026-11-24 R408 (unattended)
- **State:** no `ready` backlog item; no research-batch run queued or in progress; last run 44712462069 already recorded as E052.
- **Decision:** protocol step 4 (refill). Angles chosen because keyword checks found no prior entry: macro-forecast dispersion -> post-release drift; Asian FX overnight -> European-session EUR/USD.
- **Action:** two standard searches; one new source opened (Fed IFDP 903); no admissible item (see R408 refill note).
- **Observation for the human (not a notification):** same as R349-R407: refill passes are not producing admissible items. A human decision (new data source, relaxed refill criteria via SPEC section 11, or pausing the schedule) is needed to make progress.

## 2026-11-24 R410 (unattended)
- **State:** no `ready` backlog item; no research-batch run queued or in progress; last run 44712462069 already recorded as E052.
- **Decision:** protocol step 4 (refill). Angles chosen because keyword checks found no/one prior entry: ECB asset-purchase announcement drift; dollar swap-line usage.
- **Action:** two standard searches; one new source opened (Sosvilla-Rivero & Fernández-Fernández UCM postprint); no admissible item (see R410 refill note).
- **Observation for the human (not a notification):** same as R349-R409: refill passes are not producing admissible items. A human decision (new data source, relaxed refill criteria via SPEC section 11, or pausing the schedule) is needed to make progress.

## 2026-11-24 R411 (unattended)
- **State:** no `ready` backlog item; no research-batch run queued or in progress; last run 44712462069 already recorded as E052.
- **Decision:** protocol step 4 (refill). Angles chosen because keyword checks found the fewest prior entries: ECB accounts release drift; euro-area BoP/current-account release.
- **Action:** two standard searches; all study hits already logged, rest are press releases; no admissible item (see R411 refill note).
- **Observation for the human (not a notification):** same as R349-R410: refill passes are not producing admissible items. A human decision (new data source, relaxed refill criteria via SPEC section 11, or pausing the schedule) is needed to make progress.

## 2026-11-24 R415 (unattended)
- **State:** no `ready` backlog item; no research-batch run queued or in progress; last run 44712462069 already recorded as E052.
- **Decision:** protocol step 4 (refill). Angles chosen because keyword checks found no/one prior entry: German unemployment release drift; Chinese equity returns -> European-session EUR/USD.
- **Action:** two standard searches; one new source opened (Liu et al. arXiv 2603.10559, equities only); ECB WP 631 not openable (UNVERIFIED); no admissible item (see R415 refill note).
- **Observation for the human (not a notification):** same as R349-R414: refill passes are not producing admissible items. A human decision (new data source, relaxed refill criteria via SPEC section 11, or pausing the schedule) is needed to make progress.

## 2026-11-24 R416 (unattended)
- **State:** no `ready` backlog item; no research-batch run queued or in progress; last run 44712462069 already recorded as E052.
- **Decision:** protocol step 4 (refill). Angles chosen because keyword checks found no prior entry: US large-bank earnings releases -> intraday EUR/USD; US bond-market early-close days -> late-NY EUR/USD.
- **Action:** two standard searches; four new sources opened, none addresses either angle or gives an OOS, cost-aware direction result; no admissible item (see R416 refill note).
- **Observation for the human (not a notification):** same as R349-R415: refill passes are not producing admissible items. A human decision (new data source, relaxed refill criteria via SPEC section 11, or pausing the schedule) is needed to make progress.

## 2026-11-24 R417 (unattended)
- **State:** no `ready` backlog item; no research-batch run queued or in progress; last run 44712462069 already recorded as E052.
- **Decision:** protocol step 4 (refill). Angles chosen because keyword checks found no prior entry: volatility-targeted/filtered trend following on EUR/USD; US Treasury futures quarterly roll -> EUR/USD.
- **Action:** two standard searches; two new sources opened (Sepp-Lucic arXiv 2607.19497, Miao LJMU thesis 2006), neither gives an EUR/USD OOS, cost-aware direction result; no admissible item (see R417 refill note).
- **Observation for the human (not a notification):** same as R349-R416: refill passes are not producing admissible items. A human decision (new data source, relaxed refill criteria via SPEC section 11, or pausing the schedule) is needed to make progress.

## 2026-11-24 R418 (unattended)
- **State:** no `ready` backlog item; no research-batch run queued or in progress; last run 44712462069 already recorded as E052.
- **Decision:** protocol step 4 (refill). Angles chosen because keyword checks found no prior entry: Fourier/spectral cycle forecasting of EUR/USD; lagged daily USD/MXN return -> next-day EUR/USD.
- **Action:** two standard searches; two new sources opened (Brooks-Hinich JRSS C 2006, Klein Tank Erasmus thesis 2012), neither gives an EUR/USD OOS, cost-aware direction result admissible here; no item added (see R418 refill note).
- **Observation for the human (not a notification):** same as R349-R417: refill passes are not producing admissible items. A human decision (new data source, relaxed refill criteria via SPEC section 11, or pausing the schedule) is needed to make progress.

## 2026-11-25 R419 (unattended)
- **State:** no `ready` backlog item; no research-batch run queued or in progress; last run 44712462069 already recorded as E052.
- **Decision:** protocol step 4 (refill). Angles chosen because keyword checks found no prior entry ("Hull" 0, "Lempel" 0, "permutation" 1 passing mention): Hull moving-average rules on EUR/USD; permutation-entropy / Lempel-Ziv complexity -> EUR/USD predictability.
- **Action:** two standard searches; two new sources opened (King-Amigó arXiv 2511.16657, Hudson-Urquhart AOR 2019), neither gives an EUR/USD OOS, cost-aware direction result admissible here; no item added (see R419 refill note).
- **Observation for the human (not a notification):** same as R349-R418: refill passes are not producing admissible items. A human decision (new data source, relaxed refill criteria via SPEC section 11, or pausing the schedule) is needed to make progress.

## 2026-11-25 R423 (unattended)
- **State:** no `ready` backlog item; no research-batch run queued or in progress; last run 44712462069 already recorded as E052.
- **Decision:** protocol step 4 (refill). Angles chosen because keyword checks found no prior entry ("CFNAI"/"National Activity" 0, "Fisher transform" 0): CFNAI release -> intraday EUR/USD; Ehlers Fisher-transform rules on EUR/USD.
- **Action:** two standard searches; no new admissible source (all academic hits already logged); no item added (see R423 refill note).
- **Observation for the human (not a notification):** same as R349-R422: refill passes are not producing admissible items. A human decision (new data source, relaxed refill criteria via SPEC section 11, or pausing the schedule) is needed to make progress.

## 2026-11-25 R424 (unattended)
- **State:** no `ready` backlog item; no research-batch run queued or in progress; last run 44712462069 already recorded as E052.
- **Decision:** protocol step 4 (refill). Angles chosen because keyword checks found no prior entry ("supplementary leverage" 0, "6E roll"/"contract roll" 0): SLR / quarter-end bank constraints -> EUR/USD spot; CME EUR futures quarterly roll -> EUR/USD.
- **Action:** two standard searches; both angles turned out to be already covered under other keywords (leverage-ratio window dressing, futures quarterly roll); no new admissible source; no item added (see R424 refill note).
- **Observation for the human (not a notification):** same as R349-R423: refill passes are not producing admissible items; the keyword space is effectively exhausted. A human decision (new data source, relaxed refill criteria via SPEC section 11, or pausing the schedule) is needed to make progress.

## 2026-11-25 R425 (unattended)
- **State:** no `ready` backlog item; no research-batch run queued or in progress; last run 44712462069 already recorded as E052.
- **Decision:** protocol step 4 (refill). Angles chosen because keyword checks found no prior entry ("Alligator" 0, "Awesome" 0, "Schaff" 0): Bill Williams Alligator / Awesome Oscillator rules -> EUR/USD; Schaff Trend Cycle rules -> EUR/USD.
- **Action:** two standard searches; two new academic documents opened (Repkine MPRA 7849; Veiga Martins FEP Porto 2017), neither tests these indicators nor gives an out-of-sample cost-aware EUR/USD result; no item added (see R425 refill note).
- **Observation for the human (not a notification):** same as R349-R424: refill passes are not producing admissible items; the keyword space is effectively exhausted. A human decision (new data source, relaxed refill criteria via SPEC section 11, or pausing the schedule) is needed to make progress.

## 2026-11-25 R426 (unattended)
- **State:** no `ready` backlog item; no research-batch run queued or in progress; last run 44712462069 already recorded as E052.
- **Decision:** protocol step 4 (refill). Angles chosen because keyword checks found no prior entry ("Ultimate Oscillator" 0, "Know Sure" 0, volatility "Squeeze" 0, "Choppiness" 0): Ultimate Oscillator / KST rules -> EUR/USD; Bollinger-Keltner squeeze breakout -> EUR/USD.
- **Action:** two standard searches; three new academic documents opened (Kozhan-Salmon WP08-06; Schulmeister WIFO WP 263/2005; Das-Goswami arXiv 1807.04393), none tests these rules on EUR/USD with an out-of-sample cost-aware result; no item added (see R426 refill note).
- **Observation for the human (not a notification):** same as R349-R425: refill passes are not producing admissible items; the keyword space is effectively exhausted. A human decision (new data source, relaxed refill criteria via SPEC section 11, or pausing the schedule) is needed to make progress.

## 2026-11-25 R427 (unattended)
- **State:** no `ready` backlog item; no research-batch run queued or in progress; last run 44712462069 already recorded as E052.
- **Decision:** protocol step 4 (refill). Angles chosen because keyword checks found no prior entry ("Stochastic RSI" 0, "Mass Index" 0, "Detrended Price" 0): Stochastic RSI rules -> EUR/USD; DPO / Mass Index rules -> EUR/USD.
- **Action:** two standard searches; three new academic documents opened (Tharavanij et al. 2015; Oktaba & Grzywińska-Rąpca 2023; Gröhn 2012), none tests these rules on EUR/USD with an out-of-sample cost-aware result; no item added (see R427 refill note).
- **Observation for the human (not a notification):** same as R349-R426: refill passes are not producing admissible items; the keyword space is effectively exhausted. A human decision (new data source, relaxed refill criteria via SPEC section 11, or pausing the schedule) is needed to make progress.

## 2026-11-25 R428 (unattended)
- **State:** no `ready` backlog item; no research-batch run queued or in progress; last run 44712462069 already recorded as E052.
- **Decision:** protocol step 4 (refill). Angles chosen because keyword checks found no prior entry ("Gann" 0, "Wyckoff" 0, "market profile" 0): Gann/Wyckoff rules -> EUR/USD; market-profile value-area rules -> EUR/USD.
- **Action:** two standard searches; one new academic document opened (Hassanniakalager et al. JEF 2021), daily rule-ensemble family already covered, no Gann/Wyckoff/market-profile test; no item added (see R428 refill note).
- **Observation for the human (not a notification):** same as R349-R427: refill passes are not producing admissible items; the keyword space is effectively exhausted. A human decision (new data source, relaxed refill criteria via SPEC section 11, or pausing the schedule) is needed to make progress.

## 2026-11-25 R430 (unattended)
- **State:** no research-batch run queued or in progress (latest 44712462069, recorded as E052); no `ready` backlog item.
- **Decision:** protocol step 4 (refill). Angles chosen because keyword checks found no prior entry ("Force Index" 0, "Envelope" 0, "Linear regression channel" 0): Elder Force Index / Elder Ray -> EUR/USD; MA envelope / regression channel -> EUR/USD.
- **Action:** two standard searches; three new academic documents opened (Harris-Yilmaz 2008; Hutchinson et al. 2022; Potì-Levich-Pattitoni 2012), none tests these rules on EUR/USD intraday/daily with an OOS cost-aware result; no item added (see R430 refill note).
- **Observation for the human (not a notification):** same as R349-R429: refill passes are not producing admissible items; the keyword space is effectively exhausted. A human decision (new data source, relaxed refill criteria via SPEC section 11, or pausing the schedule) is needed to make progress.

## 2026-11-25 R431 (unattended)
- **State:** no research-batch run queued or in progress (latest 44712462069, recorded as E052); no `ready` backlog item.
- **Decision:** protocol step 4 (refill). Angles chosen because keyword checks found no prior entry ("Connors" 0, "RSI(2)" 0, "Higuchi" 0, "Fractal dimension" 0): Connors RSI(2) mean reversion -> EUR/USD; fractal-dimension regime signals -> EUR/USD.
- **Action:** two standard searches; two new documents opened (Backtrex vendor backtest; Ciucu-Paun 2015), neither gives an OOS cost-aware EUR/USD result; no item added (see R431 refill note).
- **Observation for the human (not a notification):** same as R349-R430: refill passes are not producing admissible items; the keyword space is effectively exhausted. A human decision (new data source, relaxed refill criteria via SPEC section 11, or pausing the schedule) is needed to make progress.

## 2026-11-25 R432 (unattended)
- **State:** no research-batch run queued or in progress (latest 44712462069, recorded as E052); no `ready` backlog item.
- **Decision:** protocol step 4 (refill). Angles chosen because keyword checks found no prior entry ("dynamic time warping" 0, "pattern matching" 0, "chaos" 0, "Lyapunov" 0): dynamic-time-warping / analog pattern matching -> EUR/USD; chaos / Lyapunov-exponent signals -> EUR/USD.
- **Action:** two standard searches; two new candidates selected (Tsinaslanidis-Guijarro chart-pattern paper, RiuNet; CESifo WP 3420) but neither could be opened (bot challenge; fetch-permission timeout) -> UNVERIFIED, not cited; no item added (see R432 refill note).
- **Observation for the human (not a notification):** same as R349-R431: refill passes are not producing admissible items; the keyword space is effectively exhausted. A human decision (new data source, relaxed refill criteria via SPEC section 11, or pausing the schedule) is needed to make progress.

## 2026-11-25 R433 (unattended)
- **State:** no research-batch run queued or in progress (latest 44712462069, recorded as E052); no `ready` backlog item.
- **Decision:** protocol step 4 (refill). Angles chosen because keyword checks found no prior entry ("quantitative tightening" 0, "monetary base" 0, "Divisia" 0): QT / balance-sheet announcements -> EUR/USD; money-supply growth -> EUR/USD direction.
- **Action:** two standard searches; two new sources opened (CFM DP 2021-17; NBER w33423 abstract); neither admissible; no item added (see R433 refill note).
- **Observation for the human (not a notification):** same as R349-R432: refill passes are not producing admissible items; the keyword space is effectively exhausted. A human decision (new data source, relaxed refill criteria via SPEC section 11, or pausing the schedule) is needed to make progress.

## 2026-11-25 R434 (unattended)
- **State:** no research-batch run queued or in progress (latest 44712462069, recorded as E052); no `ready` backlog item.
- **Decision:** protocol step 4 (refill). Angles chosen because keyword checks found no prior entry ("UK CPI" 0, "UK labour" 0, "UK GDP" 0): UK macro releases -> later EUR/USD drift; economic surprise indexes -> EUR/USD direction.
- **Action:** two standard searches; two new sources opened (Evans-Speight JIFMIM 2010 record; Doganov EUR MSc 2012); neither admissible; no item added (see R434 refill note).
- **Observation for the human (not a notification):** same as R349-R433: refill passes are not producing admissible items; a human decision (new data source, relaxed refill criteria via SPEC section 11, or pausing the schedule) is needed to make progress.

## 2026-11-25 R435 (unattended)
- **State:** no research-batch run queued or in progress (latest 44712462069, recorded as E052); no `ready` backlog item.
- **Decision:** protocol step 4 (refill). Angles chosen because keyword checks found no prior entry ("implied correlation" 0, "Nikkei futures" 0): FX option-implied correlation -> EUR/USD direction; overnight Nikkei futures returns -> European-session EUR/USD.
- **Action:** two standard searches; one new source opened (Castrén-Mazzotta ECB WP 447), three others opened but already logged; none admissible; no item added (see R435 refill note).
- **Observation for the human (not a notification):** same as R349-R434: refill passes are not producing admissible items; a human decision (new data source, relaxed refill criteria via SPEC section 11, or pausing the schedule) is needed to make progress.

## 2026-11-25 R436 (unattended)
- **State:** no research-batch run queued or in progress (latest 44712462069, recorded as E052); no `ready` backlog item.
- **Decision:** protocol step 4 (refill). Angles chosen because keyword checks found no prior entry ("change-point" 0, "CUSUM" 0, "conformal" 0): Bayesian online change-point / CUSUM regime signals -> EUR/USD; conformal-prediction-gated EUR/USD forecasts.
- **Action:** two standard searches; one new source opened (Tsaknaki-Lillo-Mazzarisi arXiv 2407.16376); not admissible; no item added (see R436 refill note).
- **Observation for the human (not a notification):** same as R349-R435: refill passes are not producing admissible items; a human decision (new data source, relaxed refill criteria via SPEC section 11, or pausing the schedule) is needed to make progress.

## 2026-11-25 R437 (unattended)
- **State:** no research-batch run queued or in progress (latest 44712462069, recorded as E052); no `ready` backlog item.
- **Decision:** protocol step 4 (refill). Angles chosen because keyword checks found no prior entry ("Gaussian process" 0, "reservoir" 0, "echo state" 0): Gaussian-process regression -> EUR/USD direction; echo state networks / reservoir computing -> EUR/USD.
- **Action:** two standard searches; three new sources opened (Costantini et al. JoF 2016, Ballarin et al. arXiv 2504.19623, Edlund Chalmers 2025); not admissible; no item added (see R437 refill note).
- **Observation for the human (not a notification):** same as R349-R436: refill passes are not producing admissible items; a human decision (new data source, relaxed refill criteria via SPEC section 11, or pausing the schedule) is needed to make progress.

## 2026-11-25 R438 (unattended)
- **State:** no research-batch run queued or in progress (latest 44712462069, recorded as E052); no `ready` backlog item.
- **Decision:** protocol step 4 (refill). Angles chosen because keyword checks found no prior entry ("Commodity Channel" 0, "Kolmogorov-Arnold" 0, "TabNet" 0): CCI rules -> EUR/USD; Kolmogorov-Arnold networks -> EUR/USD direction.
- **Action:** two standard searches; three new sources opened (Maitah et al. IJEFI 2016, Zafeiriou-Kalles arXiv 2405.08045, Shahria VU 2026); not admissible; no item added (see R438 refill note).
- **Observation for the human (not a notification):** same as R349-R437: refill passes are not producing admissible items; a human decision (new data source, relaxed refill criteria via SPEC section 11, or pausing the schedule) is needed to make progress.

## 2026-11-25 R440 (unattended)
- **State:** no research-batch run queued or in progress (latest 44712462069, recorded as E052); no `ready` backlog item.
- **Decision:** protocol step 4 (refill). Angles chosen because keyword checks found no prior entry ("Chronos" 0, "foundation model" 0, "fair value gap" 0, "order block" 0): time-series foundation models -> EUR/USD; ICT fair-value-gap/order-block rules -> EUR/USD.
- **Action:** two standard searches; four sources opened (arXiv 2606.27100, arXiv 2507.07296, MDPI Mathematics 14(13) 2319, FXNX blog); not admissible; no item added (see R440 refill note).
- **Observation for the human (not a notification):** same as R349-R439: refill passes are not producing admissible items; a human decision (new data source, relaxed refill criteria via SPEC section 11, or pausing the schedule) is needed to make progress.

## 2026-11-25 R441 (unattended)
- **State:** no research-batch run queued or in progress (latest 44712462069, recorded as E052); no `ready` backlog item.
- **Decision:** protocol step 4 (refill). Angles chosen because keyword checks found no prior entry ("path signature" 0, "topological" 0, "persistent homology" 0): path-signature features -> EUR/USD; persistent homology / TDA -> EUR/USD.
- **Action:** two standard searches; two new sources opened (Petric CFA blog 2025, de Favereau de Jeneret-Diamantis DSFE 2026 / arXiv 2510.19306); not admissible; no item added (see R441 refill note).
- **Observation for the human (not a notification):** same as R349-R440: refill passes are not producing admissible items; a human decision (new data source, relaxed refill criteria via SPEC section 11, or pausing the schedule) is needed to make progress.

## 2026-11-25 R442 (unattended)
- **State:** no research-batch run queued or in progress (latest 44712462069, recorded as E052); no `ready` backlog item.
- **Decision:** protocol step 4 (refill). Angles chosen because keyword checks found no prior entry ("signed jump" 0, "commercial paper" 0): signed jump variation / realized semivariance -> next-day EUR/USD; USD commercial-paper / funding spreads -> EUR/USD.
- **Action:** two standard searches; HAL signed-jumps paper bot-blocked (UNVERIFIED); AEA 2020/2021 drafts of Della Corte et al. opened (already-logged JFE 2023 paper, CDS data not in pipeline); no item added (see R442 refill note).
- **Observation for the human (not a notification):** same as R349-R441: refill passes are not producing admissible items; a human decision (new data source, relaxed refill criteria via SPEC section 11, or pausing the schedule) is needed to make progress.

## 2026-11-26 R447 (unattended)
- **Decision:** protocol step 4 (refill). No ready item; last batch run 44712462069 completed and recorded (E052); nothing queued. Angles chosen because keyword checks found no prior entry ("euro-area industrial" 0, "IP release" 0): Eurostat and US G.17 industrial production releases -> later EUR/USD drift.
- **Action:** two standard searches; relevant hits already in academic_studies.md; two new working papers not readable (UNVERIFIED); no item added (see R447 refill note).
- **Observation for the human (not a notification):** same as R349-R446: refill passes are not producing admissible items; a human decision (new data source, relaxed refill criteria via SPEC section 11, or pausing the schedule) is needed to make progress.

## 2026-11-26 R449 (unattended)
- **Decision:** protocol step 4 (refill). No ready item; last batch run 44712462069 completed and recorded (E052); nothing queued. Angles chosen because keyword checks found no prior entry ("pending home" 0, "construction spending" 0, "unemployment rate" 0): US housing releases and Eurostat unemployment release -> later EUR/USD drift.
- **Action:** two standard searches; academic hits already in research/; rest news pages; no item added (see R449 refill note).
- **Observation for the human (not a notification):** same as R349-R448: refill passes are not producing admissible items; a human decision (new data source, relaxed refill criteria via SPEC section 11, or pausing the schedule) is needed to make progress.

## 2026-11-26 R450 (unattended)
- **Decision:** protocol step 4 (refill). No ready item; last batch run 44712462069 completed and recorded (E052); nothing queued. Angles chosen because keyword checks found no prior entry ("NFIB" 0, "Survey of Consumer Expectations" 0): NFIB optimism release and NY Fed SCE release -> later EUR/USD drift.
- **Action:** two standard searches; one paper opened (Binder-Campbell-Ryngaert MPRA 117628: survey-expectations outcome, no FX); rest calendar/news pages; no item added (see R450 refill note).
- **Observation for the human (not a notification):** same as R349-R449: refill passes are not producing admissible items; a human decision (new data source, relaxed refill criteria via SPEC section 11, or pausing the schedule) is needed to make progress.

## 2026-11-26 R451 (unattended)
- **Decision:** protocol step 4 (refill). No ready item; last batch run 44712462069 completed and recorded (E052); nothing queued. Angles chosen because keyword checks found no prior entry ("US trade balance" 0, "Ministry of Finance"/"portfolio flows" 0): US trade balance release -> later EUR/USD drift; Japan MoF weekly securities flows -> EUR/USD.
- **Action:** two standard searches; academic hits already in research/; rest news/data pages; no item added (see R451 refill note).
- **Observation for the human (not a notification):** same as R349-R450: refill passes are not producing admissible items; a human decision (new data source, relaxed refill criteria via SPEC section 11, or pausing the schedule) is needed to make progress.

## 2026-11-26 R452 (unattended)
- **Decision:** protocol step 4 (refill). No ready item; last batch run 44712462069 completed and recorded (E052); nothing queued. Angles chosen because keyword checks found no prior entry ("Kansas City"/"Richmond Fed" 0, "Belgian"/"NBB" confidence 0): Richmond/Kansas City Fed manufacturing survey releases -> later EUR/USD drift; NBB business confidence release -> later EUR/USD drift.
- **Action:** two standard searches; one Richmond Fed note opened (forecasts ISM/IP, no market data); rest schedules/data/calendar pages; no item added (see R452 refill note).
- **Observation for the human (not a notification):** same as R349-R451: refill passes are not producing admissible items; a human decision (new data source, relaxed refill criteria via SPEC section 11, or pausing the schedule) is needed to make progress.

## 2026-11-26 R453 (unattended)
- **Decision:** protocol step 4 (refill). No ready item; last batch run 44712462069 completed and recorded (E052); nothing queued. Angles chosen because keyword checks found no prior entry ("Monthly Treasury Statement"/"budget deficit" 0, "bank credit" 0): US fiscal releases -> later EUR/USD drift; weekly Fed dealer-funding / bank-credit aggregates -> later EUR/USD.
- **Action:** two standard searches; Auerbach-Gorodnichenko 2016 and Adrian-Etula-Shin SR361 opened (partial reads); EUR row of SR361 OOS table not read (UNVERIFIED); no item added (see R453 refill note).
- **Housekeeping note:** local clone's `main` had 50 unpushed commits (old R346-R395 line) diverged from origin/main; left untouched, this run worked on a detached checkout of origin/main and pushed from it.
- **Observation for the human (not a notification):** same as R349-R452: refill passes are not producing admissible items; a human decision (new data source, relaxed refill criteria via SPEC section 11, or pausing the schedule) is needed to make progress.

## 2026-11-26 R454 (unattended)
- **Decision:** protocol step 4 (refill). No ready item; last batch run 44712462069 completed and recorded (E052); nothing queued. Angles chosen because keyword checks found no prior entry ("Destatis"/"German CPI" 0, "Tokyo CPI" 0): German preliminary CPI release -> later EUR/USD drift; Tokyo CPI release -> Asian-session EUR/USD.
- **Action:** three standard searches; Caruso ECARES WP 2016-32 abstract opened (contemporaneous daily surprise effects); rest news pages; no item added (see R454 refill note).
- **Housekeeping note:** local clone's `main` still diverged (old shallow R346-R395 line); left untouched, this run worked on branch `run-r454` checked out from origin/main and pushed to main from it.
- **Observation for the human (not a notification):** same as R349-R453: refill passes are not producing admissible items; a human decision (new data source, relaxed refill criteria via SPEC section 11, or pausing the schedule) is needed to make progress.

## 2026-11-26 R455 (unattended)
- **Decision:** protocol step 4 (refill). No ready item; last batch run 44712462069 completed and recorded (E052); nothing queued. Angles chosen because keyword checks found no prior entry ("loan prime"/"LPR" 0, "Eurostat flash"/"HCOB" 0): PBoC LPR fixing -> Asian-session EUR/USD; euro-area flash HICP release -> later EUR/USD drift.
- **Action:** three standard searches; Garcia-Werner IMF WP/18/167 opened (IL-swap contemporaneous reactions, no FX); rest news/data pages; no item added (see R455 refill note).
- **Housekeeping note:** local clone's `main` still diverged (old R346-R395 line); left untouched, this run worked on a detached HEAD from origin/main and pushed to main from it.
- **Observation for the human (not a notification):** same as R349-R454: refill passes are not producing admissible items; a human decision (new data source, relaxed refill criteria via SPEC section 11, or pausing the schedule) is needed to make progress.

## 2026-11-26 R456 (unattended)
- **Decision:** protocol step 4 (refill). No ready item; last batch run 44712462069 completed and recorded (E052); nothing queued. Angles chosen because keyword checks found no prior entry ("RBNZ" 0, "Bank of Korea" 0): RBNZ announcements -> later EUR/USD drift; BoK decisions -> Asian-session EUR/USD.
- **Action:** three standard searches; Kearns-Manners RBA RDP 2005-02 opened (contemporaneous, no EUR/USD); rest news pages; no item added (see R456 refill note).
- **Housekeeping note:** local `main` still diverged (old R346-R395 line); a reset was refused by the sandbox, so this run again worked on a detached HEAD from origin/main and pushed to main from it.
- **Observation for the human (not a notification):** same as R349-R455: refill passes are not producing admissible items; a human decision (new data source, relaxed refill criteria via SPEC section 11, or pausing the schedule) is needed to make progress.

## 2026-11-26 R457 (unattended)
- **Decision:** protocol step 4 (refill). No ready item; last batch run 44712462069 completed and recorded (E052); nothing queued. Angles chosen because keyword checks found no prior entry ("EM FX" 0, "ruble" 0): EM-currency lead-lag on EUR/USD; ruble shocks -> EUR/USD spillover.
- **Action:** two standard searches; Gupta-Chatterjee arXiv 2004.10560 and Lyocsa-Plihal arXiv 2205.09179 opened (no EUR/USD result, no OOS/costs); rest already logged; no item added (see R457 refill note).
- **Housekeeping note:** local `main` still diverged (old R346-R395 line); a reset was refused by the sandbox, so this run worked on a local branch `work` from origin/main and pushed to main from it.
- **Observation for the human (not a notification):** same as R349-R456: refill passes are not producing admissible items; a human decision (new data source, relaxed refill criteria via SPEC section 11, or pausing the schedule) is needed to make progress.

## 2026-11-26 R458 (unattended)
- **Decision:** protocol step 4 (refill). No ready item; last batch run 44712462069 completed and recorded (E052); nothing queued. Angles chosen because keyword checks found no prior entry ("Australian employment" 0, "Canadian employment" 0): Australian labour force release -> later EUR/USD drift; Canadian LFS release -> later EUR/USD drift.
- **Action:** two standard searches; RBA Bulletin Apr 2008 (Clifton-Plumb) and BoC SAN 2018-39 opened (contemporaneous volatility only, no EUR/USD drift, no OOS/costs); rest already logged or news pages; no item added (see R458 refill note).
- **Housekeeping note:** local `main` was reset to origin/main (clean tree, no work lost) via `git checkout -B main origin/main`.
- **Observation for the human (not a notification):** same as R349-R457: refill passes are not producing admissible items; a human decision (new data source, relaxed refill criteria via SPEC section 11, or pausing the schedule) is needed to make progress.

## 2026-11-26 R460 (unattended)
- **Decision:** protocol step 4 (refill). No ready item; last batch run 44712462069 completed and recorded (E052); nothing queued. Angles chosen because keyword checks found no prior entry ("Danmarks" 0, "Singapore" 0): DN EUR/DKK peg interventions -> EUR/USD; MAS policy statements -> Asian-session EUR/USD drift.
- **Action:** two standard searches; DN Monetary Review Q4 2016 (Spange-Sørensen) opened (EUR/DKK only, no daily intervention dates, no OOS/costs); MAS search returned calendar pages only; no item added (see R460 refill note).
- **Housekeeping note:** local `main` was stale (R395, shallow clone); confirmed it is an ancestor of origin/main and fast-forwarded (no work lost).
- **Observation for the human (not a notification):** same as R349-R459: refill passes are not producing admissible items; a human decision (new data source, relaxed refill criteria via SPEC section 11, or pausing the schedule) is needed to make progress.

## 2026-11-26 R461 (unattended)
- **Decision:** protocol step 4 (refill). No ready item; last batch run 44712462069 completed and recorded (E052); nothing queued. Angles: BoE MPC announcements -> later EUR/USD drift (new-source check; topic already logged) and SARB MPC decisions -> EUR/USD ("SARB" 0 hits).
- **Action:** two standard searches; Melvin et al. IJCB 2010 opened (GBP/USD only, no OOS/costs); SARB search returned rand-only records and statements; no item added (see R461 refill note).
- **Housekeeping note:** local `main` had diverged from origin/main (50 stale local commits R347-R395 not on origin, a different lineage from origin's R347+). Origin treated as authoritative; local lineage kept on local branch `stale-local-main-backup` (not pushed), main reset to origin/main.
- **Observation for the human (not a notification):** same as R349-R460: refill passes are not producing admissible items; a human decision (new data source, relaxed refill criteria via SPEC section 11, or pausing the schedule) is needed.

## 2026-11-26 R463 (unattended)
- **Decision:** protocol step 4 (refill). No ready item; last batch run 44712462069 completed and recorded (E052); nothing queued. Angles: BoJ Rinban operations -> Asian-session EUR/USD ("Rinban" 0 hits) and EIA weekly natural-gas storage -> EUR/USD (0 hits).
- **Action:** two standard searches; the only two study hits could not be fetched (UNVERIFIED); no item added (see R463 refill note).
- **Housekeeping note:** local `main` again diverged from origin/main (stale local R346-R395 lineage). Origin treated as authoritative; work done on local branch `run-work` from origin/main and pushed to main; local `main` left untouched.
- **Observation for the human (not a notification):** same as R349-R462: refill passes are not producing admissible items; a human decision (new data source, relaxed refill criteria via SPEC section 11, or pausing the schedule) is needed.

## 2026-11-26 R464 (unattended)
- **Decision:** protocol step 4 (refill). No ready item; last batch run 44712462069 completed and recorded (E052); nothing queued. Angles: Riksbank FX operations/policy -> EUR/USD ("Riksbank" 1 passing hit) and volume-clock / tick information bars -> EUR/USD direction ("volume clock" 0 hits).
- **Action:** two standard searches; two papers opened, neither gives an EUR/USD direction test with OOS and costs; no item added (see R464 refill note).
- **Housekeeping note:** local `main` still diverged (stale R346-R395 lineage); worked detached from origin/main and pushed HEAD to main; local `main` left untouched.
- **Observation for the human (not a notification):** same as R349-R463: refill passes are not producing admissible items; a human decision is needed.

## 2026-11-26 R466 (unattended)
- **Decision:** protocol step 4 (refill). No ready item; last batch run 44712462069 completed and recorded (E052); nothing queued. Angles: CBRT (Turkey) policy decisions -> EUR/USD ("CBRT" 0 hits) and Brazil Copom decisions -> EUR/USD ("Copom" 0 hits).
- **Action:** two standard searches; two papers opened, neither gives an EUR/USD direction test with OOS and costs; no item added (see R466 refill note).
- **Housekeeping note:** local `main` still diverged (stale R346-R395 lineage); worked on local branch `work-r466` from origin/main and pushed to main; local `main` left untouched.
- **Observation for the human (not a notification):** same as R349-R465: refill passes are not producing admissible items; a human decision is needed.

## 2026-11-27 R467 (unattended)
- **Decision:** protocol step 4 (refill). No ready item; last batch run 44712462069 completed and recorded (E052); nothing queued. Angles: Know Sure Thing (KST) and Ultimate Oscillator rules -> EUR/USD (low keyword hit counts, not yet a refill angle).
- **Action:** three standard searches; two documents opened, neither tests KST/Ultimate Oscillator on EUR/USD with OOS and costs; no item added (see R467 refill note).
- **Housekeeping note:** local `main` still diverged (stale R346-R395 lineage); worked detached from origin/main and pushed HEAD to main; local `main` left untouched.
- **Observation for the human (not a notification):** same as R349-R466: refill passes are not producing admissible items; a human decision is needed.

## 2026-11-27 R468 (unattended)
- **Decision:** protocol step 4 (refill). No ready item; last batch run 44712462069 completed and recorded (E052); nothing queued. Angles: Ehlers Fisher transform and Balance of Power rules -> EUR/USD (lowest keyword hit counts).
- **Action:** two standard searches; two documents opened, neither tests these indicators on EUR/USD with OOS and costs; no item added (see R468 refill note).
- **Housekeeping note:** local `main` still diverged (stale R346-R395 lineage); worked on a branch from origin/main and pushed it to main; local `main` left untouched.
- **Observation for the human (not a notification):** same as R349-R467: refill passes are not producing admissible items; a human decision is needed.

## 2026-11-27 R469 (unattended)
- **Decision:** protocol step 4 (refill). No ready item; last batch run 44712462069 completed and recorded (E052); nothing queued. Angles: Michigan consumer-sentiment release and Garman-Klass range volatility -> EUR/USD (lowest keyword hit counts).
- **Action:** two standard searches; one document opened, it forecasts volatility rather than direction; no item added (see R469 refill note).
- **Housekeeping note:** local `main` still diverged (stale lineage); worked on a branch from origin/main and pushed it to main; local `main` left untouched.
- **Observation for the human (not a notification):** same as R349-R468: refill passes are not producing admissible items; a human decision is needed.

## 2026-11-27 R470 (unattended)
- **Decision:** protocol step 4 (refill). No ready item; last batch run 44712462069 completed and recorded (E052); nothing queued. Angles: empirical mode decomposition hybrids and Amihud/Roll/realized illiquidity -> EUR/USD (lowest keyword hit counts).
- **Action:** two standard searches; two documents opened (Mouton-Hoffman NCTA 2014: EUR/USD 30-min 2013 only, multiple horizons, causality of EMD not established; Realized Illiquidity, Mgmt Sci: US equities only); no item added (see R470 refill note).
- **Housekeeping note:** local `main` was diverged (stale lineage); saved it as local branch `stale-local-main` and reset local `main` to origin/main before working.
- **Observation for the human (not a notification):** same as R349-R469: refill passes are not producing admissible items; a human decision is needed.

## 2026-11-27 R471 (unattended)
- **Decision:** protocol step 4 (refill). No ready item; last batch run 44712462069 completed and recorded (E052); nothing queued. Angles: Ecofin/Eurogroup meetings and IMF WEO releases -> EUR/USD (lowest keyword hit counts among remaining candidates).
- **Action:** two standard searches; two documents opened (BdF WP 859: ECB communication, absolute changes only; Norges Bank Staff Memo 5/2026: CPI/policy surprises, contemporaneous only); no item added (see R471 refill note).
- **Housekeeping note:** local `main` still diverged (stale lineage); worked on a branch from origin/main and pushed it to main; local `main` left untouched.
- **Observation for the human (not a notification):** same as R349-R470: refill passes are not producing admissible items; a human decision is needed.

## 2026-11-27 R472 (unattended)
- **Decision:** protocol step 4 (refill). No ready item; last batch run 44712462069 completed and recorded (E052); nothing queued. Angles: euro-area bank equities (SX7E) and VSTOXX changes -> EUR/USD (low keyword hit counts among remaining candidates).
- **Action:** two standard searches; one document opened (Dunis-Kellard-Snaith JBF 2013 abstract: implied-volatility forecasting, not direction); no item added (see R472 refill note).
- **Housekeeping note:** local `main` still diverged (stale lineage); worked on a branch from origin/main and pushed it to main; local `main` left untouched.
- **Observation for the human (not a notification):** same as R349-R471: refill passes are not producing admissible items; a human decision is needed.

## 2026-11-27 R473 (unattended)
- **Decision:** protocol step 4 (refill). No ready item; last batch run 44712462069 completed and recorded (E052); nothing queued. Angles: Kyle-lambda / price-impact state and OU mean reversion with trailing stops -> EUR/USD (low keyword hit counts among remaining candidates).
- **Action:** two standard searches; two documents opened (Bugaenko arXiv 2004.08290: equity price impact; Temnov arXiv 1507.01610: weekly EUR/USD OU/trailing-stop, re-optimised parameters, no spread cost); no item added (see R473 refill note).
- **Housekeeping note:** local `main` was diverged (stale lineage); saved as local branch `stale-local-main-backup`, reset local `main` to origin/main before working.
- **Observation for the human (not a notification):** same as R349-R472: refill passes are not producing admissible items; a human decision is needed.

## 2026-11-27 R474 (unattended)
- **Decision:** protocol step 4 (refill). No ready item; last batch run 44712462069 completed and recorded (E052); nothing queued. Angles: Ehlers Laguerre RSI and Guppy multiple moving averages -> EUR/USD (no prior keyword hits).
- **Action:** two standard searches; two documents opened (Onorieru NOVA IMS 2025: GA-tuned RSI+ADX, EUR/USD OOS -20.42%; Leung Erasmus 2009: emerging-market currencies only); no item added (see R474 refill note).
- **Housekeeping note:** local `main` was a shallow-clone ancestor of origin/main; fast-forwarded.
- **Observation for the human (not a notification):** same as R349-R473: refill passes are not producing admissible items; a human decision is needed.

## 2026-11-27 R475 (unattended)
- **Decision:** protocol step 4 (refill). No ready item; last batch run 44712462069 completed and recorded (E052); nothing queued. Angles: Ulcer index / drawdown-state rules and Klinger volume oscillator -> EUR/USD (lowest keyword hit counts among ~35 candidates checked).
- **Action:** two standard searches; no new document opened (only vendor pages or already-logged sources); no item added (see R475 refill note).
- **Housekeeping note:** local `main` was a shallow clone with unrelated truncated history; worked on detached HEAD at origin/main and pushed HEAD:main.
- **Observation for the human (not a notification):** same as R349-R474: refill passes are not producing admissible items; keyword checks show the indicator/calendar search space is essentially exhausted. A human decision is needed (e.g. approve a new data source, a val confirmation, or pause the hourly schedule).

## 2026-11-27 R477 (unattended)
- **Decision:** protocol step 4 (refill). No ready item; last batch run 44712462069 completed and recorded (E052); nothing queued. Angles: triple-barrier/meta-labeling and visibility-graph features -> EUR/USD (0 keyword hits each).
- **Action:** two standard searches; opened arXiv 2404.01866 (partial, results unread) and arXiv 2605.01300 (verbatim); no item added (see R477 refill note).
- **Housekeeping note:** local `main` had stale diverged commits (R386-R395); reset local main to origin/main before working.
- **Observation for the human (not a notification):** Rak (2026) VGRSI is a verified EUR/USD intraday claim with costs, but not pre-registrable without the unpublished SL/TP grid; a human could decide whether to approve a replication with a stated grid (would be a new trial with parameters set here).

## 2026-11-27 R478 (unattended)
- **Decision:** protocol step 4 (refill). No ready item; last batch run 44712462069 completed and recorded (E052); nothing queued. Angles: Uridashi issuance and entropy-regime filters -> EUR/USD (0 keyword hits each).
- **Action:** two standard searches; opened DOI 10.1007/s10203-023-00427-9 (partial) and arXiv 2312.16637v3 (partial); no item added (see R478 refill note).
- **Housekeeping note:** local clone was shallow with a stale `main` (R346-R395); reset local main to origin/main (stale tip kept as local branch backup-stale-main, not pushed).

## 2026-11-27 R479 (unattended)
- **Decision:** protocol step 4 (refill). No ready item; last batch run 44712462069 completed and recorded (E052); nothing queued. Angles: Tokyo 15:00 option cut and option-expiry pinning -> EUR/USD.
- **Action:** two standard searches; only already-logged papers (Ito-Yamada NBER w21518) and broker/news expiry lists; no item added (see R479 refill note).
- **Housekeeping note:** local `main` again diverged from origin/main (stale history); worked on branch `run-r479` from origin/main and pushed it to origin/main; local main untouched.

## 2026-11-27 R480 (unattended)
- **Decision:** protocol step 4 (refill). No ready item; last batch run 44712462069 completed and recorded (E052); nothing queued. Angles: Dukascopy SWFX sentiment index and outside-day/key-reversal/overreaction patterns -> EUR/USD.
- **Action:** two standard searches; opened NTU weekend-overreaction paper (EUR/USD alpha n.s., same mechanism as rejected E020) and Essex directional-changes paper (10-min, one year of EUR/USD, numbers UNVERIFIED); no item added (see R480 refill note).
- **Housekeeping note:** local `main` still diverged from origin/main (stale history); worked on branch `run-r480` from origin/main and pushed it to origin/main; local main untouched.

## 2026-11-27 R481 (unattended)
- **Decision:** protocol step 4 (refill). No ready item; last batch run 44712462069 completed and recorded (E052); nothing queued. Angles: US Thanksgiving/Black Friday thin sessions and officials' verbal FX statements -> EUR/USD direction.
- **Action:** two standard searches; opened Dewachter-Erdemlioglu-Gnabo-Lecourt KU Leuven DPS 13.04 (EUR/USD jumps/volatility after oral interventions, unsigned, no direction/OOS/costs); HAL 09071 blocked (not cited); no item added (see R481 refill note).
- **Housekeeping note:** local `main` had diverged from origin/main (stale history); reset local main to origin/main before working.

## 2026-11-27 R482 (unattended)
- **Decision:** protocol step 4 (refill). No ready item; last batch run 44712462069 completed and recorded (E052); nothing queued. Angles: point-and-figure rules and Dow-Theory-style trend rules -> EUR/USD.
- **Action:** two standard searches; opened Rubio EconWPA 0405033 (daily USD crosses 1975-2004, no euro, no P&F, no OOS; efficient after costs) and Cardoso ISCTE MSc 2019 (MACD/RSI, EUR/USD figures UNVERIFIED); no item added (see R482 refill note).
- **Housekeeping note:** local `main` again stale/diverged from origin/main; worked on branch `run-r482` created from origin/main and pushed to main (local main left untouched).

## 2026-11-27 R484 (unattended)
- **Decision:** protocol step 4 (refill). No ready item; last batch run 44712462069 completed and recorded (E052); nothing queued. Angles: FX last-look rejection asymmetry and big-figure round-number barriers -> EUR/USD.
- **Action:** two standard searches; opened Cartea-Jaimungal-Walton arXiv 1806.04460 (theory only, no data) and CORE 459166611 (Caporale-Plastun-Oliinyk, already logged); no item added (see R484 refill note).
- **Housekeeping note:** local `main` had diverged from origin/main (stale history); saved it as branch `stale-local-main` and reset local main to origin/main before working.

## 2026-11-27 R485 (unattended)
- **Decision:** protocol step 4 (refill). No ready item; last batch run 44712462069 completed and recorded (E052); nothing queued. Angles: EUR-specific (dollar-factor residual) move -> next-day reversal, and survey exchange-rate forecast dispersion -> EUR/USD.
- **Action:** two standard searches; opened Hertrich (Bayreuth dissertation 2025, G10 portfolios) and the IDEAS record of Cavusoglu-Neveu (JoF 2015, metadata only); no item added (see R485 refill note).
- **Housekeeping note:** local `main` again diverged from origin/main (stale history, 50 commits); left it untouched and worked on a branch from origin/main, pushed to origin main.

## 2026-11-27 R486 (unattended)
- **Decision:** protocol step 4 (refill). No ready item; last batch run 44712462069 completed and recorded (E052); nothing queued. Angles: recent (2026) arXiv intraday-predictability studies with OOS and costs, and limit-order-book queue/depth imbalance -> EUR/USD direction.
- **Action:** two standard searches; opened arXiv 2605.04004 (MNQ futures only, no FX); no item added (see R486 refill note).
- **Housekeeping note:** local `main` again diverged from origin/main (stale history, 50 commits); saved it as branch `backup-stale-main` and reset local main to origin/main.

## 2026-11-27 R487 (unattended)
- **Decision:** protocol step 4 (refill). No ready item; last batch run 44712462069 completed and recorded (E052); nothing queued. Angles: Williams-fractal breakout rules -> EUR/USD, and Bollinger-band squeeze (volatility contraction) breakouts -> intraday EUR/USD.
- **Action:** two standard searches; opened arXiv 1807.04393 (Indian sector indices, no FX/direction) and the HKU copy of Hsu-Taylor-Wang (already logged R373); no item added (see R487 refill note).
- **Housekeeping note:** local `main` had diverged from origin/main again (stale history, 50 commits); saved it as branch `stale-local-main-backup` and reset local main to origin/main.

## 2026-11-27 R488 (unattended)
- **Decision:** protocol step 4 (refill). No ready item; last batch run 44712462069 completed and recorded (E052); nothing queued. Angles: continental-euro-area holidays with London open (Ascension/Whit Monday/Corpus Christi) -> EUR/USD, and Korean Chuseok closure -> Asian-session EUR/USD.
- **Action:** two standard searches; top hits already logged (Batrinca et al. 2018 R351, Roodbar 2018 R396) or news/calendar pages; no item added (see R488 refill note).
- **Housekeeping note:** local `main` was again a stale diverged history; a hard reset was refused by the environment, so this run worked on branch `run-r488` created from origin/main and pushed it to main. Local `main` left untouched.

## 2026-11-27 R489 (unattended)
- **Decision:** protocol step 4 (refill). No ready item; last batch run 44712462069 completed and recorded (E052); nothing queued. Angles: natural disasters (earthquakes/hurricanes) -> EUR/USD, and US Treasury semiannual FX report releases -> EUR/USD.
- **Action:** two standard searches; opened IMF WP/24/186 and van Donk (Erasmus 2020), neither studies EUR/USD; FX-report hits were press releases only, ~2 events/yr below power floor; no item added (see R489 refill note).
- **Housekeeping note:** local `main` still a stale diverged history (ahead 50/behind 50); worked on branch `run-20261127` from origin/main and pushed it to main. Local `main` left untouched.

## 2026-11-27 R490 (unattended)
- **Decision:** protocol step 4 (refill). No ready item; last batch run 44712462069 completed and recorded (E052); nothing queued. Angles: quote inter-arrival durations (ACD) -> EUR/USD direction, and NAHB housing index release -> EUR/USD.
- **Action:** two standard searches; ACD hit was Cai-Zhang (already logged R140; venue/year EFM 2016 now verified, appended entry), tick horizon below cost hurdle; NAHB hits were calendar/news pages only; no item added (see R490 refill note).
- **Housekeeping note:** local `main` was a stale shallow clone history; fetched deeper and fast-forwarded to origin/main.

## 2026-11-28 R491 (unattended)
- **Decision:** protocol step 4 (refill). No ready item; last batch run 44712462069 completed and recorded (E052); nothing queued. Angles: euro-area monthly balance of payments release -> EUR/USD, and US month-/quarter-end repo (SOFR) spikes -> EUR/USD.
- **Action:** two standard searches; BoP hits were ECB press releases only; repo hits were funding/CIP-basis material on a line already closed (R138); no item added (see R491 refill note).
- **Housekeeping note:** local `main` had diverged (50/50) from origin/main; saved it as a local backup branch and reset `main` to origin/main.

## 2026-11-28 R493 (unattended)
- **Decision:** protocol step 4 (refill). No ready item; last batch run 44712462069 completed and recorded (E052); nothing queued. Angles: ECB euro-area bank lending survey release -> EUR/USD, and Philadelphia Fed manufacturing survey release -> EUR/USD.
- **Action:** two standard searches; hits were press releases, news and calendar pages only; no item added (see R493 refill note).
- **Housekeeping note:** local `main` was again stale vs origin/main (shallow clone); worked on a detached checkout of origin/main and pushed HEAD to main.

## 2026-11-28 R494 (unattended)
- **Decision:** protocol step 4 (refill). No ready item; last batch run 44712462069 completed and recorded (E052); nothing queued. Angles: German state (Landtag) election weekends -> Monday EUR/USD, and European Commission economic forecast releases -> EUR/USD.
- **Action:** two standard searches; hits were news, opinion and unrelated institutional pages only; no item added (see R494 refill note).
- **Housekeeping note:** local `main` in the reused clone holds stale unpushed commits (R386-R395) that diverge from origin/main; left untouched (backup branch `stale-local-main-backup`), worked on branch `run-r494` from origin/main and pushed HEAD to main.

## 2026-11-28 R495 (unattended)
- **Decision:** protocol step 4 (refill). No ready item; last batch run 44712462069 completed and recorded (E052); nothing queued. Angles: EU excessive deficit procedure decisions -> EUR/USD, and Eurostat EDP deficit/debt notifications -> EUR/USD.
- **Action:** two standard searches; one paper opened (EC DP 235: sovereign spreads only); no item added (see R495 refill note).
- **Housekeeping note:** reused clone's local `main` (stale R386-R395) reset to origin/main; stale commits remain on `stale-local-main-backup`.

## 2026-11-28 R496 (unattended)
- **Decision:** protocol step 4 (refill). No ready item; last batch run 44712462069 completed and recorded (E052); nothing queued. Angles: DeMarker oscillator rules -> EUR/USD, and zero-lag / Tillson T3 moving averages -> EUR/USD.
- **Action:** two standard searches; one paper opened (arXiv 2407.08036 tube oscillator: 1-second data, in-sample only); no item added (see R496 refill note).
- **Housekeeping note:** reused clone's local `main` was again stale/divergent; worked on detached origin/main and pushed HEAD:main; local `main` left untouched.

## 2026-11-28 R497 (unattended)
- **Decision:** protocol step 4 (refill). No ready item; last batch run 44712462069 completed and recorded (E052); nothing queued. Angles: Woodie pivot points -> intraday EUR/USD, and Raschke Turtle Soup / Holy Grail failed-breakout rules -> EUR/USD.
- **Action:** two standard searches; only vendor/education/script pages, no study; no item added (see R497 refill note).
- **Housekeeping note:** reused clone's local `main` was again stale/divergent; worked on new branch `run-r497` from origin/main and pushed HEAD:main; local `main` left untouched.

## 2026-11-28 R498 (unattended)
- **Decision:** protocol step 4 (refill). No ready item; last batch run 44712462069 completed and recorded (E052); nothing queued. Angles: Eurosystem weekly financial statement releases -> EUR/USD, and Coppock / classic daily rule families on currencies with OOS and costs.
- **Action:** two standard searches; opened Neely-Weller WP 2011-021 and Kuang-Schröder-Wang IJF 2014; no item added (see R498 refill note).
- **Housekeeping note:** reused clone's local `main` was stale/divergent (50/50); saved it as local branch `backup-stale-local-main` and reset `main` to origin/main.

## 2026-11-28 R499 (unattended)
- **Decision:** protocol step 4 (refill). No ready item; last batch run 44712462069 completed and recorded (E052); nothing queued. Angles: Italian BTP auction results -> EUR/USD, and Norges Bank announced daily FX purchases -> EUR/USD.
- **Action:** two standard searches; opened BSIC (Bocconi Students Investment Club) Norges Bank FX article; CESifo WP 5357 not fetchable (UNVERIFIED); no item added (see R499 refill note).
- **Housekeeping note:** reused clone's local `main` was again stale/divergent (50/50); reset `main` to origin/main (old commits remain in reflog / were already superseded on origin).

## 2026-11-28 R500 (unattended)
- **Decision:** protocol step 4 (refill). No ready item; last batch run 44712462069 completed and recorded (E052); nothing queued. Angles: Asian life-insurer FX hedging flows -> EUR/USD, and Japan MoF weekly portfolio flows -> EUR/USD.
- **Action:** two standard searches; opened BIS Paper 161 landing page (PDF not readable); no item added (see R500 refill note).
- **Housekeeping note:** reused clone's local `main` was again stale/divergent (50/50); saved it as local branch `backup/stale-local-main` and reset `main` to origin/main.

## 2026-11-28 R501 (unattended)
- **Decision:** protocol step 4 (refill). No ready item; last batch run 44712462069 completed and recorded (E052); nothing queued. Angles: BLS payroll benchmark revisions -> EUR/USD, and political pressure on the Fed -> EUR/USD.
- **Action:** two standard searches; opened NBER WP 26308 and arXiv:2610.32300; no item added (see R501 refill note).
- **Housekeeping note:** reused clone's local `main` was again stale/divergent (50/50); left it untouched and worked on branch `run-r501` tracking origin/main.

## 2026-11-28 R502 (unattended)
- **Open questions:** none ready in research/backlog.md; all `Next experiment` fields closed (E052 closed NONE, B65 unearned).
- **Decision:** protocol step 4 (refill). No ready item; last batch run 44712462069 completed and recorded (E052); nothing queued. Angles: solar eclipses -> EUR/USD, and Japanese NISA / investment-trust outbound flows -> EUR/USD.
- **Action:** two standard searches; no study opened (hits were vendor/news pages); no item added (see R502 refill note).
- **Housekeeping note:** reused clone's local `main` still stale/divergent; left it untouched and worked on branch `run-r502` tracking origin/main.

## 2026-11-28 R503 (unattended)
- **Open questions:** none ready in research/backlog.md; all `Next experiment` fields closed (E052 closed NONE, B65 unearned).
- **Decision:** protocol step 4 (refill). No ready item; last batch run 44712462069 completed and recorded (E052); nothing queued. Angles: ECB Consumer Expectations Survey releases -> EUR/USD, and NY Fed Survey of Consumer Expectations releases -> EUR/USD.
- **Action:** two standard searches; opened MPRA 117628 (Binder-Campbell-Ryngaert); no item added (see R503 refill note).
- **Housekeeping note:** reused clone's local `main` still stale/divergent (50/50); left it at a692e48 (also saved as branch `stale-main-a692e48`) and worked on branch `run-r503` tracking origin/main.

## 2026-11-28 R504 (unattended)
- **Open questions:** none ready in research/backlog.md; all `Next experiment` fields closed (E052 closed NONE, B65 unearned).
- **Decision:** protocol step 4 (refill). No ready item; last batch run 44712462069 completed and recorded (E052); nothing queued. Angles: Euribor fixing (11:00 CET) -> intraday EUR/USD, and variance-ratio / return-autocorrelation predictability of intraday EUR/USD.
- **Action:** two standard searches; no new study opened (hits were EMMI/wiki pages or papers already logged); no item added (see R504 refill note).
- **Housekeeping note:** reused clone's local `main` still stale/divergent; left it untouched and worked on branch `run-r504` tracking origin/main.

## 2026-11-28 R505 (unattended)
- **Decision:** protocol step 4 (refill). No ready item; last batch run 44712462069 completed and recorded (E052); nothing queued. Angles: Conference Board Leading Economic Index release -> later EUR/USD drift, and China monthly trade-balance release -> EUR/USD.
- **Action:** two standard searches; no new study opened (hits were broker/calendar pages or papers already logged); no item added (see R505 refill note).
- **Housekeeping note:** reused clone's local `main` still stale/divergent; left it untouched and worked on branch `run-R505` tracking origin/main.

## 2026-11-28 R506 (unattended)
- **Decision:** protocol step 4 (refill). No ready item; last batch run 44712462069 completed and recorded (E052); nothing queued. Angles: Eurostat euro-area unemployment release -> EUR/USD, and Swiss CPI release -> EUR/USD (spillover via CHF).
- **Action:** two standard searches; no new study opened (hits were broker headline pages or papers already logged); no item added (see R506 refill note).
- **Housekeeping note:** renamed the reused clone's stale/divergent local `main` to a `stale-main-backup-*` branch (not pushed, nothing deleted) and recreated `main` from origin/main.

## 2026-11-28 R507 (unattended)
- **Decision:** protocol step 4 (refill). No ready item; last batch run 44712462069 completed and recorded (E052); nothing queued. Angles: European Commission Economic Sentiment Indicator release -> EUR/USD, and European Commission seasonal economic forecast publication -> EUR/USD.
- **Action:** two standard searches; no new study opened (hits were calendar/headline pages or papers already logged); no item added (see R507 refill note).
- **Housekeeping note:** reused clone's local `main` was again divergent (shallow-history artefact); saved it as local branch `backup-stale-main` (not pushed, nothing deleted) and reset `main` to origin/main.

## 2026-11-28 R508 (unattended)
- **Decision:** protocol step 4 (refill). No ready item; last batch run 44712462069 completed and recorded (E052); nothing queued. Angles: ISTAT Italian business/consumer confidence release -> EUR/USD, and Australian CPI release -> Asian-session EUR/USD.
- **Action:** two standard searches; no new study opened (hits were calendar/headline pages or a paper already logged); no item added (see R508 refill note).
- **Housekeeping note:** reused clone's local `main` again divergent (shallow-history artefact); left it untouched and worked on local branch `run` from origin/main, pushed HEAD:main.

## 2026-11-28 R509 (unattended)
- **Decision:** protocol step 4 (refill). No ready item; last batch run 44712462069 completed and recorded (E052); nothing queued. Angles: China CPI/PPI release -> Asian-session EUR/USD, and Korea first-20-days export data -> EUR/USD.
- **Action:** two standard searches; no new study opened (hits were headline/news pages or a paper already logged); no item added (see R509 refill note).
- **Housekeeping note:** reused clone's local `main` was divergent (stale history); saved it as local branch `stale-local-main-backup` and reset local `main` to origin/main.

## 2026-11-28 R510 (unattended)
- **Decision:** protocol step 4 (refill). No ready item; last batch run 44712462069 completed and recorded (E052); nothing queued. Angles: Global Dairy Trade auctions -> Asian-session EUR/USD (spillover), and Greek debt-crisis (Grexit) news in 2015 -> EUR/USD.
- **Action:** two standard searches; two studies opened (Stein, Boston Fed WP 23-1; Haupenthal-Neuenkirch, Trier RP 8/16); neither covers EUR/USD or implies a post-event drift; no item added (see R510 refill note).
- **Housekeeping note:** reused clone's local `main` was divergent (stale history); renamed it to local branch `stale-local-main-backup` (not pushed) and recreated local `main` from origin/main.
- 2026-11-28 R511: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: yen-carry unwind -> next-day EUR/USD; MAS statements -> Asian-session EUR/USD. Result: no item added.
- 2026-11-28 R512: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: Eurosystem collateral-framework announcements -> EUR/USD; EU Russia sanctions packages -> EUR/USD. Result: no item added (see R512 refill note). Housekeeping: reused clone's local `main` again divergent/stale (R347-R395 unpushed history); left untouched and worked on local branch `run-r512` from origin/main, pushed to origin main.
- 2026-11-28 R513: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: Bank Indonesia decisions -> Asian-session EUR/USD; Central Bank of Chile surprises -> EUR/USD. Result: no item added (see R513 refill note). Housekeeping: reused clone local `main` still divergent/stale; left untouched, worked on local branch `run-r513` from origin/main.
- 2026-11-28 R514: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: Reserve Bank of India decisions -> Asian-session EUR/USD; Bank of Thailand surprises -> EUR/USD. Result: no item added (see R514 refill note). Housekeeping: reused clone local `main` still divergent/stale; left untouched, worked on local branch `run-r514` from origin/main.
- 2026-11-29 R516: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: Bank Negara Malaysia statements -> Asian-session EUR/USD; BCRP Peru surprises -> EUR/USD. Result: no item added (see R516 refill note). Housekeeping: reused clone local `main` divergent/stale; saved as local branch `stale-local-main-backup` (not pushed) and reset local `main` to origin/main.
- 2026-11-29 R517: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: Czech National Bank announcements -> EUR/USD; Narodowy Bank Polski surprises -> EUR/USD. Result: no item added (see R517 refill note). Housekeeping: reused clone local `main` divergent/stale again; left untouched, worked on local branch `run-r517` from origin/main.
- 2026-11-29 R518: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: Bank of Israel rate decisions -> EUR/USD; National Bank of Romania announcements -> EUR/USD. Result: no item added (see R518 refill note). Housekeeping: reused clone local `main` was divergent/stale; reset local `main` to origin/main (old commits remain in reflog and `stale-local-main-backup`).
- 2026-11-29 R519: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: interdealer order flow / dealer behaviour (Bjønnes-Rime) -> EUR/USD; US Treasury convenience yield -> EUR/USD. Result: no item added (see R519 refill note). Housekeeping: reused clone local `main` was divergent/stale; reset local `main` to origin/main.
- 2026-11-29 R520: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: Norges Bank announced oil-fund FX transactions -> EUR/USD; GPIF rebalancing announcements -> EUR/USD. Result: no item added (see R520 refill note). Housekeeping: reused clone local `main` divergent/stale; left untouched, worked on local branch `run-r520` from origin/main.
- 2026-11-29 R521: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: Fed USD swap-line announcements -> EUR/USD; US Supreme Court rulings -> EUR/USD. Result: no item added (see R521 refill note). Housekeeping: reused clone was on a detached HEAD with stale divergent local `main`; saved as local branch `backup-stale-main` (not pushed) and reset local `main` to origin/main.
- 2026-11-29 R522: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: US TIC monthly release -> EUR/USD; US initial jobless claims -> EUR/USD. Result: no item added (see R522 refill note). Housekeeping: reused clone had stale divergent local `main` (shallow-clone artefact); left untouched, worked on detached HEAD at origin/main.
- 2026-11-29 R524: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: euro-area enlargement -> EUR/USD; Eurostat EDP fiscal notifications -> EUR/USD. Result: no item added (see R524 refill note). Housekeeping: reused clone had stale divergent local `main`; left untouched, worked on detached HEAD at origin/main.
- 2026-11-29 R525: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: German debt-brake reform announcements -> EUR/USD; WEF Davos week -> EUR/USD. Result: no item added (see R525 refill note). Housekeeping: reused clone had stale divergent local `main`; left untouched, worked on local branch `run-r525` from origin/main.
- 2026-11-29 R526: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: German Constitutional Court rulings on ECB programmes -> EUR/USD; EU NGEU/SURE bond syndications -> EUR/USD. Result: no item added (see R526 refill note). Housekeeping: reused clone had stale divergent local `main`; left untouched, worked on detached HEAD at origin/main.
- 2026-11-29 R527: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: US credit spreads / excess bond premium -> EUR/USD; BofA Fund Manager Survey positioning -> EUR/USD. Result: no item added (see R527 refill note). Housekeeping: reused clone had stale divergent local `main`; saved as local branch `stale-local-main-backup` (not pushed) and reset local `main` to origin/main.
- 2026-11-29 R528: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: large daily US equity declines -> next-day EUR/USD; BTP-Bund spread changes -> EUR/USD. Result: no item added (see R528 refill note). Housekeeping: reused clone had stale divergent local main; renamed to stale-local-main-backup (local only) and rebuilt main from origin/main.
- 2026-11-29 R529: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: US mega-cap tech earnings releases -> Asian-session EUR/USD; Fed speeches/communication sentiment -> EUR/USD. Result: no item added (see R529 refill note). Housekeeping: reused clone had stale divergent local main (R3xx commits not on origin); kept as local-only branch backup-local-main-stale, main rebuilt from origin/main.
- 2026-11-29 R530: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: US sovereign rating actions -> EUR/USD; BoJ Rinban JGB purchase operations -> Asian-session EUR/USD. Result: no item added (see R530 refill note). Housekeeping: reused clone had stale divergent local main; left untouched, worked on local branch `work` from origin/main.
- 2026-11-29 R531: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: daily inside-bar breakout on EUR/USD; narrow-range/volatility-contraction breakout in currency futures. Result: no item added (see R531 refill note). Housekeeping: reused clone had stale divergent local main; left untouched, worked on local branch work-r531 from origin/main.
- 2026-11-29 R533: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: platinum/palladium price changes -> EUR/USD; commercial news-sentiment indices -> EUR/USD. Result: no item added (see R533 refill note). Housekeeping: reused clone had stale divergent local main; left untouched, worked on local branch run-r533 from origin/main.
- 2026-11-29 R534: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: idiosyncratic (non-dollar-factor) EUR component mean reversion; HF lead-lag GBP/USD, USD/JPY -> EUR/USD. Result: no item added (see R534 refill note). Housekeeping: reused clone had stale divergent local main; left untouched, worked on local branch run-r534 from origin/main.
- 2026-11-29 R535: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: credit impulse -> EUR/USD; German Finanzagentur quarterly issuance-plan announcements -> EUR/USD. Result: no item added (see R535 refill note). Housekeeping: reused clone had stale divergent local main; left untouched, worked on local branch run-r535 from origin/main.
- 2026-11-29 R536: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: US productivity/unit labor costs release -> EUR/USD; ECB wage tracker releases -> EUR/USD. Result: no item added (see R536 refill note). Housekeeping: reused clone had stale divergent local main; left untouched, worked on local branch run-r536 from origin/main.
- 2026-11-29 R537: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: IMF/World Bank Spring/Annual Meetings -> EUR/USD; IMF Article IV publications -> EUR/USD. Result: no item added (see R537 refill note). Housekeeping: reused clone had stale divergent local main; left untouched, worked on local branch run-r537 from origin/main.
- 2026-11-29 R538: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: US equity quadruple-witching days -> EUR/USD; MSCI index rebalancing dates -> EUR/USD. Result: no item added (see R538 refill note). Housekeeping: reused clone had stale divergent local main; left untouched, worked on local branch run-r538 from origin/main.
- 2026-11-30 R540: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: 50/200-day golden/death cross -> EUR/USD; currency-momentum crashes / market-state-conditional FX momentum -> EUR/USD. Result: no item added (see R540 refill note). Housekeeping: reused clone had stale divergent local main; saved as local-only branch backup/stale-local-main, main reset to origin/main.
- 2026-11-30 R541: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: US Treasury quarterly refunding announcements -> EUR/USD; US debt-ceiling/government-shutdown episodes -> EUR/USD. Result: no item added (see R541 refill note). Housekeeping: reused clone had stale divergent local main (50 unpushed old commits); saved as local-only branch backup/local-main-stale, reset local main to origin/main.
- 2026-11-30 R543: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: euro-area/German construction PMI releases -> EUR/USD; ACEA EU new-car registrations -> EUR/USD. Result: no item added (see R543 refill note). Housekeeping: reused clone had stale divergent local main; left untouched, worked on local branch work from origin/main.
- 2026-11-30 R544: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: Eurostat preliminary flash GDP releases -> EUR/USD; ECB weekly financial statement / balance-sheet size -> EUR/USD. Result: no item added (see R544 refill note). Housekeeping: reused clone had stale divergent local main; left untouched, worked detached from origin/main.
- 2026-11-30 R545: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: Fed overnight reverse repo usage -> EUR/USD; German federal election outcomes -> EUR/USD. Result: no item added (see R545 refill note). Housekeeping: stale divergent local main saved as local-only branch stale-local-main-backup; local main reset to origin/main.
- 2026-11-30 R546: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: pension/insurer FX hedge-ratio rebalancing -> EUR/USD; Polish zloty/CEE FX lead -> EUR/USD. Result: no item added (see R546 refill note). Housekeeping: reused clone had stale divergent local main; left untouched, worked on local branch run-2026-11-30 from origin/main.
- 2026-11-30 R547: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: US yield-curve slope changes -> later EUR/USD; CME 6E futures volume/open interest -> EUR/USD. Result: no item added (see R547 refill note). Housekeeping: local main had diverged from origin (stale commits kept on local branch backup-stale-main, not pushed); reset to origin/main.
- 2026-11-30 R548: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: EUR/USD bid-ask spread level/widening -> later EUR/USD return; overnight vs daytime return decomposition/reversal. Result: no item added (see R548 refill note). Housekeeping: local main had diverged from origin (local main left untouched); worked on local branch run-2026-11-30 from origin/main.
- 2026-11-30 R549: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: US import price index release -> later EUR/USD; consumer inflation-expectations survey releases -> later EUR/USD. Result: no item added (see R549 refill note). Housekeeping: reused clone had stale divergent local main (left untouched); worked detached from origin/main.
- 2026-11-30 R550: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: RBA policy announcements -> later EUR/USD; ECB monthly balance-of-payments/current-account release -> later EUR/USD. Result: no item added (see R550 refill note). Housekeeping: reused clone had divergent local main with unrelated history; saved as local-only branch stale-local-main, local main reset to origin/main.
- 2026-11-30 R551: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: semiconductor equity index return -> next-day EUR/USD; South Korean export data release -> later EUR/USD. Result: no item added (see R551 refill note). Housekeeping: reused clone had divergent local main (left untouched); worked detached from origin/main.
- 2026-11-30 R552: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: China quarterly GDP release -> Asian-session EUR/USD; Japanese preliminary GDP release -> EUR/USD. Result: no item added (see R552 refill note). Housekeeping: reused clone had a stale divergent local main; saved as local branch backup-stale-main and reset main to origin/main.
- 2026-11-30 R553: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: Italian ISTAT preliminary CPI release -> later EUR/USD; infrequent-rebalancing intraday periodicity (Bogousslavsky JF 2016) -> EUR/USD. Result: no item added (see R553 refill note). Housekeeping: reused clone had stale divergent local main; saved as local branch stale-local-main-backup and reset main to origin/main.
- 2026-11-30 R554: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: US G.19 consumer credit release -> later EUR/USD; Spanish registered unemployment release -> later EUR/USD. Result: no item added (see R554 refill note). Housekeeping: reused clone had stale divergent local main (left untouched); worked detached from origin/main.
- 2026-11-30 R555: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: US wholesale/business inventories releases -> later EUR/USD; Dallas Fed manufacturing survey release -> later EUR/USD. Result: no item added (see R555 refill note). Housekeeping: reused clone had stale divergent local main (left untouched); worked detached from origin/main.
- 2026-11-30 R556: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: Swiss KOF Economic Barometer release -> later EUR/USD; Eurostat euro-area trade balance release -> later EUR/USD. Result: no item added (see R556 refill note). Housekeeping: reused clone had stale divergent local main (left untouched); worked on branch run-r556 from origin/main, pushed to main.
- 2026-11-30 R557: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: EURC/USDC stablecoin DEX order flow -> later EUR/USD; CFTC Commitments of Traders euro positioning -> next-week EUR/USD. Result: no item added (see R557 refill note). Housekeeping: clone was detached; checked out main tracking origin/main.
- 2026-11-30 R558: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: US BLS PPI release -> later EUR/USD; German Destatis PPI release -> later EUR/USD. Result: no item added (see R558 refill note). Housekeeping: reused clone had stale divergent local main; saved as local-only branch stale-local-main and reset main to origin/main.
- 2026-11-30 R559: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: Case-Shiller home price release -> later EUR/USD; Eurostat euro-area unemployment release -> later EUR/USD. Result: no item added (see R559 refill note). Housekeeping: reused clone had stale divergent local main (left untouched); worked detached from origin/main.
- 2026-11-30 R560: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: Swedish CPI release -> later EUR/USD; lumber futures returns -> later EUR/USD. Result: no item added (see R560 refill note). Housekeeping: reused clone had stale divergent local main (left untouched); worked on branch run-20261130 from origin/main.
- 2026-11-30 R562: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: Destatis German retail sales release -> later EUR/USD; Canadian Ivey PMI release -> later EUR/USD. Result: no item added (see R562 refill note). Housekeeping: local main fast-forwarded to origin/main.
- 2026-12-01 R563: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: Japanese MoF trade balance release -> later Asian-session EUR/USD; Stats NZ GDP release -> later Asian-session EUR/USD. Result: no item added (see R563 refill note). Housekeeping: clone was detached; checked out main tracking origin/main.
- 2026-12-01 R564: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: lagged USD/MXN return -> next-day EUR/USD; RBI USD/INR intervention -> later EUR/USD. Result: no item added (see R564 refill note).
- 2026-12-01 R565: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: Swiss FSO real retail sales release -> later EUR/USD; Irish CSO GDP releases -> later EUR/USD. Result: no item added (see R565 refill note). Housekeeping: clone was detached; checked out main tracking origin/main.
- 2026-12-01 R567: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: Statistik Austria/OeNB/WIFO releases -> later EUR/USD; Croatia euro-adoption decision -> EUR/USD. Result: no item added (see R567 refill note). Housekeeping: clone was detached; checked out main tracking origin/main.
- 2026-12-02 R568: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: Statistics Netherlands (CBS) releases -> later EUR/USD; Slovak/Lithuanian releases -> later EUR/USD. Result: no item added (see R568 refill note). Housekeeping: clone was detached; checked out main and fast-forwarded to origin/main.
- 2026-12-02 R569: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: Statistics Norway CPI release -> later EUR/USD; Czech National Bank rate decisions -> later EUR/USD. Result: no item added (see R569 refill note). Housekeeping: clone was detached; checked out main tracking origin/main.
- 2026-12-02 R570: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: French AFT OAT auctions -> later EUR/USD; Spanish Tesoro bond auctions -> later EUR/USD. Result: no item added (see R570 refill note). Housekeeping: clone was detached; checked out main and fast-forwarded to origin/main.
- 2026-12-02 R571: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: HKMA weak-side Convertibility Undertaking interventions -> later EUR/USD; Taiwan CBC quarterly policy meetings -> later Asian-session EUR/USD. Result: no item added (see R571 refill note). Housekeeping: clone was detached; checked out main and fast-forwarded to origin/main.
- 2026-12-02 R572: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: Central Bank of Iceland rate decisions -> later EUR/USD; Baltic statistics-office releases -> later EUR/USD. Result: no item added (see R572 refill note). Housekeeping: clone was detached; checked out main tracking origin/main.
- 2026-12-02 R573: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: SAMA repo-rate decisions -> later EUR/USD; Kuwaiti dinar basket peg / CBK operations -> later EUR/USD. Result: no item added (see R573 refill note). Housekeeping: clone was detached; checked out main and fast-forwarded to origin/main.
- 2026-12-02 R574: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: CFETS RMB basket / PBoC counter-cyclical factor -> later EUR/USD; ERM II central-bank intervention -> later EUR/USD. Result: no item added (see R574 refill note). Housekeeping: clone was on detached HEAD; reset to origin/main before work.
- 2026-12-02 R575: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: BSP Monetary Board rate decisions -> later Asian-session EUR/USD; Luxembourg/Malta/Cyprus statistics releases -> later EUR/USD. Result: no item added (see R575 refill note). Housekeeping: clone was on detached HEAD; reset main to origin/main before work.
- 2026-12-02 R578: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: Central Bank of Tunisia dinar basket -> later EUR/USD; National Bank of Kazakhstan FX interventions -> later EUR/USD. Result: no item added (see R578 refill note). Housekeeping: clone was on detached HEAD; reset main to origin/main before work.
- 2026-12-02 R580: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: Bulgaria euro-adoption milestones -> later EUR/USD; CBN naira unification -> later EUR/USD. Result: no item added (see R580 refill note). Housekeeping: clone was on detached HEAD; reset main to origin/main before work.
- 2026-12-02 R581: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: Central Bank of Sri Lanka policy announcements -> later EUR/USD; Central Bank of Kenya MPC/FX operations -> later EUR/USD. Result: no item added (see R581 refill note). Housekeeping: clone was on detached HEAD; checked out main and pulled before work.
- 2026-12-02 R583: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: Bank of Mauritius FX interventions -> later EUR/USD; Bank of Jamaica B-FXITT auctions -> later EUR/USD. Result: no item added (see R583 refill note). Observation for the human (not a notification): same as R349-R582; refill passes have not produced an admissible item since R307, and the search space is exhausted. A human decision is needed (approve a new data source such as a FRED key for B6/B12, a val confirmation, or pause the hourly schedule). Housekeeping: clone was on detached HEAD (at origin/main); checked out main and fast-forwarded.
- 2026-12-02 R584: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: Bank of Uganda FX interventions -> later EUR/USD; Bank of Tanzania MPC announcements -> later EUR/USD. Result: no item added (see R584 refill note). Observation for the human (not a notification): same as R349-R583; refill passes have not produced an admissible item since R307. A human decision is needed (new data source, val confirmation, or pausing the hourly schedule). Housekeeping: clone was on detached HEAD; checked out main at origin/main.
- 2026-12-02 R585: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: Banco Central del Uruguay FX interventions/announcements -> later EUR/USD; Bank of Mongolia FX interventions -> later EUR/USD. Result: no item added (see R585 refill note). Observation for the human (not a notification): same as R349-R584; refill passes have not produced an admissible item since R307. A human decision is needed (new data source, val confirmation, or pausing the hourly schedule). Housekeeping: clone was on detached HEAD at origin/main; checked out main and fast-forwarded.
- 2026-12-03 R586: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: Central Bank of Armenia FX interventions -> later EUR/USD; National Bank of Moldova FX interventions -> later EUR/USD. Result: no item added (see R586 refill note). Observation for the human (not a notification): same as R349-R585; refill passes have not produced an admissible item since R307. A human decision is needed (new data source, val confirmation, or pausing the hourly schedule). Housekeeping: clone was on detached HEAD at origin/main; checked out main and fast-forwarded.
- 2026-12-03 R587: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: Banco Central de Costa Rica FX interventions -> later EUR/USD; Banco Central del Paraguay FX interventions -> later EUR/USD. Result: no item added (see R587 refill note). Observation for the human (not a notification): same as R349-R586; refill passes have not produced an admissible item since R307. A human decision is needed (new data source, val confirmation, or pausing the hourly schedule). Housekeeping: clone was on detached HEAD; checked out main and fast-forwarded.
- 2026-12-03 R588: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: Banco de Guatemala FX interventions -> later EUR/USD; BCRD Dominican Republic policy/FX -> later EUR/USD. Result: no item added (see R588 refill note). Observation for the human (not a notification): same as R349-R587; no admissible item since R307. A human decision is needed (new data source, val confirmation, or pausing the hourly schedule). Housekeeping: clone was on detached HEAD; checked out main and fast-forwarded.
- 2026-12-03 R589: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: Bank of Zambia FX interventions -> later EUR/USD; Bank of Namibia repo-rate announcements -> later EUR/USD. Result: no item added (see R589 refill note). Observation for the human (not a notification): same as R349-R588; no admissible item since R307. A human decision is needed (new data source, val confirmation, or pausing the hourly schedule). Housekeeping: clone was on detached HEAD; checked out main and fast-forwarded.
- 2026-12-03 R590: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: Banco de Mocambique FX stabilisation -> later EUR/USD; Reserve Bank of Malawi devaluations -> later EUR/USD. Result: no item added (see R590 refill note). Observation for the human (not a notification): same as R349-R589; no admissible item since R307. A human decision is needed (new data source, val confirmation, or pausing the hourly schedule).
- 2026-12-03 R593: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: Central Bank of Uzbekistan FX interventions -> later EUR/USD; National Bank of the Kyrgyz Republic FX interventions -> later EUR/USD. Result: no item added (see R593 refill note). Observation for the human (not a notification): same as R349-R592; no admissible item since R307. A human decision is needed (new data source, val confirmation, or pausing the hourly schedule). Housekeeping: clone was on detached HEAD; checked out main and fast-forwarded.
- 2026-12-03 R594: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: NBRB Belarus FX policy -> later EUR/USD; National Bank of Tajikistan FX auctions -> later EUR/USD. Result: no item added (see R594 refill note). Observation for the human (not a notification): same as R349-R593; no admissible item since R307. A human decision is needed (new data source, val confirmation, or pausing the hourly schedule).
- 2026-12-03 R595: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: Central Bank of Trinidad and Tobago FX interventions -> later EUR/USD; Reserve Bank of Fiji basket peg/devaluation -> later EUR/USD. Result: no item added (see R595 refill note). Observation for the human (not a notification): same as R349-R594; no admissible item since R307. A human decision is needed (new data source, val confirmation, or pausing the hourly schedule).
- 2026-12-03 R596: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: Bank of Papua New Guinea FX rationing/interventions -> later EUR/USD; Central Bank of Barbados USD peg/FX flows -> later EUR/USD. Result: no item added (see R596 refill note). Observation for the human (not a notification): same as R349-R595; no admissible item since R307. A human decision is needed (new data source, val confirmation, or pausing the hourly schedule). Housekeeping: clone was on detached HEAD; checked out main at origin/main.
- 2026-12-03 R597: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: Bank of Guyana FX management -> later EUR/USD; Banque de la Republique d'Haiti FX interventions -> later EUR/USD. Result: no item added (see R597 refill note). Observation for the human (not a notification): same as R349-R596; no admissible item since R307. A human decision is needed (new data source, val confirmation, or pausing the hourly schedule). Housekeeping: clone was on detached HEAD; checked out main and fast-forwarded.
- 2026-12-03 R598: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: Centrale Bank van Suriname FX interventions -> later EUR/USD; Central Bank of The Bahamas peg/capital controls -> later EUR/USD. Result: no item added (see R598 refill note). Observation for the human (not a notification): same as R349-R597; no admissible item since R307. A human decision is needed (new data source, val confirmation, or pausing the hourly schedule). Housekeeping: clone was on detached HEAD; checked out main and fast-forwarded.
- 2026-12-03 R599: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: Brunei currency board/BND-SGD interchangeability -> later EUR/USD; Central Bank of Seychelles FX purchases -> later EUR/USD. Result: no item added (see R599 refill note). Observation for the human (not a notification): same as R349-R598; no admissible item since R307. A human decision is needed (new data source, val confirmation, or pausing the hourly schedule). Housekeeping: clone was on detached HEAD; checked out main and fast-forwarded.
- 2026-12-03 R600: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: BCEAO policy-rate decisions under the CFA franc euro peg -> later EUR/USD; Cabo Verde escudo euro peg -> later EUR/USD. Result: no item added (see R600 refill note). Observation for the human: ~290 consecutive refill passes since E052 (2026-11-20) have added no item; the angles are now euro/USD-pegged micro-currencies whose USD rate is EUR/USD by construction, so further passes of this kind have near-zero expected yield. 0 trials.
- 2026-12-03 R601: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: ECB USD tender operations -> later EUR/USD; ECB reserve maintenance period end -> EUR/USD. Result: no item added. Decision: the experiment pipeline (backlog -> experiment) has been stalled for ~290 consecutive runs since 2026-11-20 and cannot be unblocked within the rules, so this run sends the protocol's one-time 'pipeline blocked' notice and records it in agent_logs/LEADS.md. Future runs must not repeat the notice. 0 trials.
- 2026-12-03 R602: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: US equity last-half-hour return -> next-session EUR/USD; year-end USD funding squeeze -> late-December EUR/USD. Result: no item added (see R602 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials.
- 2026-12-03 R603: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: US Treasury TIC monthly release -> later EUR/USD; Eurex Bund futures quarterly roll -> EUR/USD. Result: no item added (see R603 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD; checked out main and fast-forwarded.
- 2026-12-03 R604: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: DAX/Euro Stoxx 50 futures intraday lead over EUR/USD; intraday realized kurtosis -> next-day EUR/USD. Result: no item added (see R604 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials.
- 2026-12-03 R605: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: LLM news sentiment -> next-day EUR/USD; currency futures basis -> later EUR/USD spot. Result: no item added (see R605 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD at origin/main; checked out main and fast-forwarded.
- 2026-12-03 R606: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: OAT-Bund spread change -> next-day EUR/USD; European Council summits -> EUR/USD. Result: no item added (see R606 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials.
- 2026-12-03 R607: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: Asian-session cross-pair move -> later European-session EUR/USD; overnight Treasury yield change -> intraday EUR/USD. Result: no item added (see R607 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials.
- 2026-12-03 R608: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: satellite/AIS vessel-tracking trade nowcasts -> EUR/USD; satellite night-time lights -> EUR/USD. Result: no item added (see R608 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials.
- 2026-12-03 R609: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: ECB digital-euro/CBDC announcements -> EUR/USD; US midterm elections -> EUR/USD. Result: no item added (see R609 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials.
- 2026-12-04 R610: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: European temperature/heating-degree-day shocks -> EUR/USD; container freight indices -> EUR/USD. Result: no item added (see R610 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials.
- 2026-12-04 R611: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: CME Euro FX CVOL / CVOL skew -> later EUR/USD direction; FX option skew / crash-risk -> next-day EUR/USD. Result: no item added (see R611 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD; checked out main tracking origin/main.
- 2026-12-04 R613: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: NBIM (Norwegian oil fund) rebalancing/currency flows -> EUR/USD; euro-area flash PMI release -> post-release EUR/USD drift. Result: no item added (see R613 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD; checked out main and fast-forwarded.
- 2026-12-04 R614: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: US federal government shutdowns -> EUR/USD; May / euro-area dividend-season seasonality -> EUR/USD. Result: no item added (see R614 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD; checked out main and fast-forwarded.
- 2026-12-04 R615: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: Nvidia / mega-cap AI earnings releases -> next-session EUR/USD (re-check of R529); gold-ETF flows -> later EUR/USD. Result: no item added (see R615 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD; checked out main and fast-forwarded; reinstalled package (3 tests failed on missing module before pip install -e).
- 2026-12-04 R616: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: recent ML exchange-rate predictability (Aysun-Guldi UCF WP 2026-01); overnight-vs-intraday return decomposition applied to FX. Result: no item added (see R616 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD; checked out main and fast-forwarded.
- 2026-12-04 R617: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: US spot-Bitcoin-ETF flows -> next-day EUR/USD; offshore USD/CNH Asian-session move -> European-session EUR/USD. Result: no item added (see R617 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials.
- 2026-12-04 R618: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: Korea NPS FX trading/hedging -> EUR/USD; US Treasury implied volatility (MOVE) -> next-day EUR/USD. Result: no item added (see R618 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials.
- 2026-12-04 R619: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: KOSPI / Asian equity overnight move -> European-session EUR/USD; UK LDI / gilt-market stress -> EUR/USD. Result: no item added (see R619 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD; checked out main and fast-forwarded.
- 2026-12-04 R620: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: ECB Financial Stability Review publication -> EUR/USD; euro area Bank Lending Survey release -> EUR/USD. Result: no item added (see R620 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD again; checked out main and fast-forwarded.
- 2026-12-04 R621: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: wide-range-day (range expansion) -> next-day EUR/USD continuation; realized good/bad semivariance -> next-day EUR/USD direction. Result: no item added (see R621 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD again; checked out main and fast-forwarded.
- 2026-12-04 R622: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: RSI divergence -> EUR/USD reversal; MACD histogram sign change -> EUR/USD direction. Result: no item added (see R622 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD again; checked out main and fast-forwarded.
- 2026-12-04 R623: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: 2026 ML intraday FX strategy selection under costs; quarter-hour periodic algorithmic trading -> short-horizon reversal. Result: no item added (see R623 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials.
- 2026-12-04 R624: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: limit-order-book depth/volume imbalance -> short-horizon EUR/USD; US Treasury TIC monthly release -> EUR/USD. Result: no item added (see R624 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD again; checked out main and fast-forwarded.
- 2026-12-04 R625: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: central-bank information shocks (Jarocinski-Karadi decomposition) -> post-announcement EUR/USD drift; shadow-rate / unconventional-policy differential -> EUR/USD forecasting. Result: no item added (see R625 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD again; checked out main and fast-forwarded.
- 2026-12-04 R626: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: month-end pension/hedge-ratio rebalancing flows -> EUR/USD; equity-FX correlation sign -> conditional EUR/USD response. Result: no item added (see R626 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD again; checked out main and fast-forwarded.
- 2026-12-04 R627: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: FX option dealer gamma exposure -> EUR/USD; Fed reserve balances / weekly balance-sheet changes -> EUR/USD. Result: no item added (see R627 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD again; checked out main and fast-forwarded.
- 2026-12-04 R628: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: euro area government bond redemption/coupon reinvestment flows -> EUR/USD; CFTC TFF leveraged-fund positioning -> EUR/USD. Result: no item added (see R628 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD again; checked out main and fast-forwarded.
- 2026-12-04 R629: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: daily FX carry-factor (HML_FX / dollar carry) return -> next-day EUR/USD; volatility-managed EUR/USD exposure. Result: no item added (see R629 refill note). The one-time PIPELINE BLOCKED notice (R601) is not resent.
- 2026-12-04 R630: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: multi-horizon moving-average trend factor in currencies -> EUR/USD; recent intraday predictability with OOS and costs. Result: no item added (see R630 refill note). The one-time PIPELINE BLOCKED notice (R601) is not resent. 0 trials. Housekeeping: clone was on detached HEAD again; checked out main and fast-forwarded.
- 2026-12-04 R631: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: AAII / investor-sentiment surveys -> EUR/USD; recurrence quantification analysis -> EUR/USD. Result: no item added (see R631 refill note). The one-time PIPELINE BLOCKED notice (R601) is not resent. 0 trials. Housekeeping: clone was on detached HEAD again; checked out main and fast-forwarded.
- 2026-12-04 R632: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: Eurostat preliminary flash GDP -> EUR/USD; Destatis German GDP flash -> EUR/USD. Result: no item added (see R632 refill note). The one-time PIPELINE BLOCKED notice (R601) is not resent. 0 trials. Housekeeping: clone was on detached HEAD again; checked out main and fast-forwarded.
- 2026-12-04 R633: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: US presidential cycle -> USD / EUR/USD; US equity closing auction / market-on-close flows -> EUR/USD. Result: no item added (see R633 refill note). The one-time PIPELINE BLOCKED notice (R601) is not resent. 0 trials. Housekeeping: clone was on detached HEAD again; checked out main and fast-forwarded.
- 2026-12-05 R634: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: tick-rule signed order flow -> next-interval EUR/USD; Spanish/Italian services PMI surprise -> EUR/USD. Result: no item added (see R634 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD; checked out main and fast-forwarded.
- 2026-12-05 R635: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: SVM daily EUR/USD direction; cross-sectional currency strength across EUR crosses -> EUR/USD. Result: no item added (see R635 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD at origin/main; checked out main.
- 2026-12-05 R636: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: fed-funds-futures-implied policy-path change -> next-day EUR/USD; flash / price-dislocation events -> subsequent reversal. Result: no item added (see R636 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD at origin/main; checked out main.
- 2026-12-05 R637: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: ECB Executive Board speeches -> EUR/USD; US 2s10s slope change -> next-day EUR/USD. Result: no item added (see R637 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD; checked out main and reset to origin/main.
- 2026-12-05 R638: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: NY Fed Weekly Economic Index -> next-week EUR/USD; real-time macro-news / nowcast revisions -> EUR/USD. Result: no item added (see R638 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD; checked out main and pulled.
- 2026-12-05 R639: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: FOMC dissent votes -> EUR/USD; yen carry unwind / USD/JPY drop -> next-day EUR/USD. Result: no item added (see R639 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD; checked out main and pulled.
- 2026-12-05 R640: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: rolling variance-ratio regime -> next-day EUR/USD; German Bund auction tail/bid-to-cover -> EUR/USD. Result: no item added (see R640 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD; checked out main and reset to origin/main.
- 2026-12-05 R641: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: quote-arrival intensity bursts -> EUR/USD direction; BoE MPC decisions -> EUR/USD. Result: no item added (see R641 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD; checked out main and pulled; statsmodels was missing from the environment (test_markov_switch failed) until `pip install -e ".[dev]"` was re-run.
- 2026-12-05 R642: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: weekly Fed custody holdings for foreign official accounts -> next-week EUR/USD; Japanese life-insurer foreign-bond hedging -> EUR/USD. Result: no item added (see R642 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD; checked out main at origin/main.
- 2026-12-05 R643: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: supranational/reverse-Yankee bond issuance swapped across EUR/USD -> EUR/USD; US bond-market-only holidays / early closes -> EUR/USD. Result: no item added (see R643 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD; checked out main and fast-forwarded.
- 2026-12-05 R644: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: ECB Survey of Monetary Analysts publication -> EUR/USD; national flash CPI (DE/ES/FR) -> EUR/USD. Result: no item added (see R644 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD; checked out main and fast-forwarded.
- 2026-12-05 R645: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: US Treasury supply shocks (auction announcements) -> EUR/USD; IMF WEO releases / meetings -> EUR/USD. Result: no item added (see R645 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD; checked out main at origin/main.
- 2026-12-05 R646: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: Baker Hughes weekly rig count -> EUR/USD; China monthly FX-reserve announcement -> EUR/USD. Result: no item added (see R646 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD; checked out main and fast-forwarded to origin/main.
- 2026-12-05 R647: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: South Korea 20-day/monthly export release -> EUR/USD; Japan monthly trade balance -> EUR/USD. Result: no item added (see R647 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD at origin/main; checked out main.
- 2026-12-05 R648: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: daily cross-currency lead-lag -> next-day EUR/USD; commodity-currency/commodity daily returns -> next-day EUR/USD. Result: no item added (see R648 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD; checked out main and fast-forwarded.
- 2026-12-05 R649: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: Bloomberg Dollar Spot Index annual reweighting -> EUR/USD; Fed H.4.1 weekly release -> EUR/USD. Result: no item added (see R649 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD; checked out main and fast-forwarded.
- 2026-12-05 R650: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: migrant remittance flows / payday -> EUR/USD; referendums / election nights -> EUR/USD. Result: no item added (see R650 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD; checked out main at origin/main.
- 2026-12-05 R651: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: Euro Stoxx 50 dividend futures -> EUR/USD; US buyback blackout windows -> EUR/USD. Result: no item added (see R651 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD; checked out main and fast-forwarded; statsmodels missing again, re-installed (pytest 464 passed).
- 2026-12-05 R652: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: emerging-market currency/equity moves -> next-day EUR/USD; ECB APP purchase volumes -> EUR/USD. Result: no item added (see R652 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD; checked out main at origin/main.
- 2026-12-05 R653: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: official reserve-manager rebalancing -> EUR/USD; Norges Bank FX-transaction announcements -> EUR/USD. Result: no item added (see R653 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD; checked out main and fast-forwarded; statsmodels missing again, re-installed (pytest 464 passed).
- 2026-12-05 R654: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: new 2026 intraday EUR/USD predictability papers; ECB press-conference tone -> EUR/USD. Result: no item added (see R654 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD; checked out main and fast-forwarded.
- 2026-12-05 R655: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: US high-yield credit-spread changes -> next-day EUR/USD; terror attacks -> EUR/USD. Result: no item added (see R655 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD; checked out main and pulled.
- 2026-12-05 R656: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: G-SIB year-end window dressing -> December EUR/USD; Fed standing/FIMA repo usage -> EUR/USD. Result: no item added (see R656 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD; checked out main at origin/main.
- 2026-12-05 R657: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: FOMC blackout-period dollar drift -> EUR/USD; FOMC statement/minutes text similarity -> EUR/USD. Result: no item added (see R657 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD; checked out main at origin/main.
- 2026-12-06 R658: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: euro-area bank-equity stress -> next-day EUR/USD; euro-area labour strikes -> EUR/USD. Result: no item added (see R658 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials.
- 2026-12-06 R659: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: euro-area government bond coupon/redemption dates -> EUR/USD; US quarterly tax payment dates -> EUR/USD. Result: no item added (see R659 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD; checked out main and fast-forwarded; pytest 464 passed.
- 2026-12-06 R660: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: MiFID II regime change -> EUR/USD intraday structure; EBS tick-size decimalization -> EUR/USD clustering/predictability. Result: no item added (see R660 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD; checked out main at origin/main; pytest 464 passed.
- 2026-12-06 R661: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: OECD composite leading indicators -> EUR/USD; euro-area negotiated wages / ECB wage tracker -> EUR/USD. Result: no item added (see R661 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD; checked out main at origin/main; pytest 464 passed.
- 2026-12-06 R662: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: weekend crypto return/volatility -> Monday EUR/USD; Taiwan life-insurer hedging / TWD -> EUR/USD. Result: no item added (see R662 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials.
- 2026-12-06 R663: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: Japanese retail margin-trader positioning -> EUR/USD; Big Mac index / PPP valuation -> later EUR/USD. Result: no item added (see R663 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD; checked out main at origin/main; pytest 464 passed.
- 2026-12-06 R664: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: EU weekly gas-storage data -> EUR/USD; tourism seasonal flows -> EUR/USD. Result: no item added (see R664 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials.
- 2026-12-06 R665: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: Fed SLOOS release -> EUR/USD; TARGET2 balances -> EUR/USD. Result: no item added (see R665 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD; checked out main at origin/main; pytest 464 passed.
- 2026-12-06 R666: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: Fed standing repo usage / repo spikes -> EUR/USD; Fed Board discount-rate minutes -> EUR/USD. Result: no item added (see R666 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD; checked out main at origin/main; pytest 464 passed.
- 2026-12-09 R667: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: financial stress / conditions index -> next-week EUR/USD; inflation-nowcast surprises -> EUR/USD drift. Result: no item added (see R667 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD; checked out main at origin/main; pytest 464 passed.
- 2026-12-09 R668: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: German fiscal / debt-brake announcements -> EUR/USD drift; Ukraine ceasefire / peace-talk headlines -> EUR/USD. Result: no item added (see R668 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD; checked out main at origin/main; pytest 464 passed.
- 2026-12-09 R669: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: US mutual-fund flows into international funds -> later EUR/USD; jet-fuel prices / air traffic -> EUR/USD. Result: no item added (see R669 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD; checked out main at origin/main; pytest 464 passed.
- 2026-12-09 R670: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: US Treasury supply surprises -> later EUR/USD; US equity close-to-open return -> later EUR/USD. Result: no item added (see R670 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD; checked out main at origin/main; pytest 464 passed.
- 2026-12-09 R671: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: lithium prices -> later EUR/USD; US share-buyback flows -> later USD. Result: no item added (see R671 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD; checked out main at origin/main; pytest 464 passed.
- 2026-12-09 R672: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: US money-market-fund flows -> later EUR/USD; Indeed job postings -> later EUR/USD. Result: no item added (see R672 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD; checked out main at origin/main; pytest 464 passed.
- 2026-12-09 R673: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: fertiliser prices -> later EUR/USD; soft-commodity (cocoa/coffee) prices -> later EUR/USD. Result: no item added (see R673 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD; checked out main at origin/main; pytest 464 passed.
- 2026-12-09 R674: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: MBA weekly mortgage-applications release -> EUR/USD; high-frequency US card-spending data -> later EUR/USD. Result: no item added (see R674 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD; checked out main and fast-forwarded.
- 2026-12-09 R675: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: ESG/sustainable-fund flows -> later EUR/USD; low Rhine water levels -> later EUR/USD. Result: no item added (see R675 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD; checked out main and fast-forwarded; pytest 464 passed.
- 2026-12-09 R676: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: base-metal (aluminium/nickel) prices -> later EUR/USD; steel prices -> later EUR/USD. Result: no item added (see R676 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD; checked out main and fast-forwarded; pytest 464 passed.
- 2026-12-09 R677: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: uranium prices -> later EUR/USD; soft-commodity (sugar/rubber) prices -> later EUR/USD. Result: no item added (see R677 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD; checked out main at origin/main; pytest 464 passed.
- 2026-12-09 R678: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: cyberattack announcements -> later EUR/USD; FX venue outages -> EUR/USD direction. Result: no item added (see R678 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD; checked out main and fast-forwarded; pytest 464 passed.
- 2026-12-09 R679: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: currency-speculator positioning/unwinding -> next-week EUR/USD; Swift euro payment share -> later EUR/USD. Result: no item added (see R679 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD; checked out main and fast-forwarded; pytest 464 passed.
- 2026-12-09 R681: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: central-bank gold purchases -> later EUR/USD; Magnificent Seven / mega-cap tech returns -> next-day EUR/USD. Result: no item added (see R681 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD; checked out main and fast-forwarded; statsmodels re-installed; pytest 464 passed.
- 2026-12-09 R682: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: European wind power / electricity output -> later EUR/USD; inter-meeting ECB speeches -> post-event EUR/USD drift. Result: no item added (see R682 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone already on main, up to date; pytest 464 passed.
- 2026-12-09 R683: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: NY Fed GSCPI -> later EUR/USD; European labour strikes -> EUR/USD. Result: no item added (see R683 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD; checked out main and fast-forwarded; statsmodels re-installed; pytest 464 passed.
- 2026-12-09 R684: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: ECB SAFE survey releases -> EUR/USD; real-estate/REIT returns -> next-day EUR/USD. Result: no item added (see R684 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD; checked out main and fast-forwarded; pytest 464 passed.
- 2026-12-10 R685: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: aircraft orders / aerospace USD hedging -> later EUR/USD; European luxury-stock returns -> next-day EUR/USD. Result: no item added (see R685 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD; checked out main and reset to origin/main; pytest 464 passed.
- 2026-12-10 R686: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: unhedged European equity ETF flows -> next-day EUR/USD; currency-hedged Europe ETF flows -> later EUR/USD. Result: no item added (see R686 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD; checked out main and pulled; statsmodels re-installed; pytest 464 passed.
- 2026-12-10 R687: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: European pharma-sector stock returns -> next-day EUR/USD; patent filings / innovation -> EUR/USD. Result: no item added (see R687 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD; checked out main and pulled; statsmodels re-installed; pytest 464 passed.
- 2026-12-10 R688: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: ECB CISS systemic-stress changes -> next-day EUR/USD; ECB transmission-protection (TPI) announcement surprises -> later EUR/USD. Result: no item added (see R688 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD; checked out main and pulled; pytest 464 passed.
- 2026-12-10 R689: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: OAT-Bund spread changes -> next-day EUR/USD; USDT/stablecoin premia or flows -> later EUR/USD. Result: no item added (see R689 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD behind origin; checked out main and pulled; pytest 464 passed.
- 2026-12-10 R690: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: Australian superannuation hedge rebalancing -> EUR/USD; Kangaroo bond issuance by European issuers -> EUR/USD. Result: no item added (see R690 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD; checked out main and reset to origin/main; pytest 464 passed.
- 2026-12-10 R691: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: Red Sea / Suez shipping disruptions -> EUR/USD; transfer-entropy information flow -> EUR/USD. Result: no item added (see R691 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD behind origin; checked out main and pulled; pytest 464 passed.
- 2026-12-10 R692: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: Plaza / Mar-a-Lago accord dollar headlines -> EUR/USD; effective fed funds vs IORB pressure -> next-day EUR/USD. Result: no item added (see R692 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD; checked out main and reset to origin/main; pytest 464 passed (statsmodels re-installed).
- 2026-12-10 R693: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: Bund repo specialness / collateral scarcity -> next-day EUR/USD; SNB weekly sight-deposit changes -> next-week EUR/USD. Result: no item added (see R693 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD; checked out main and fast-forwarded; package re-installed (statsmodels missing); pytest 464 passed.
- 2026-12-10 R694: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: FX-option dealer vanna/charm hedging flows -> later EUR/USD; Bundesbank-president / national-governor statements -> later EUR/USD. Result: no item added (see R694 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD; checked out main and reset to origin/main; package re-installed; pytest 464 passed.
- 2026-12-10 R695: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: daily COVID-19 case/death counts -> next-day EUR/USD; ECB Economic Bulletin release days -> EUR/USD. Result: no item added (see R695 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD; checked out main (up to date with origin); pytest 464 passed.
- 2026-12-10 R696: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: US winter storms / weather shocks -> later EUR/USD; China trade-data release days -> EUR/USD. Result: no item added (see R696 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD; checked out main and pulled; package re-installed; pytest 464 passed.
- 2026-12-10 R697: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: ECB press-conference vocal/facial emotion -> later EUR/USD; Fed-chair press-conference voice tone -> later EUR/USD. Result: no item added (see R697 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD; checked out main and pulled; package re-installed; pytest 464 passed.
- 2026-12-10 R698: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: CEE currency (PLN/HUF) moves -> next-day EUR/USD; EUR/CHF / SNB floor regime -> EUR/USD. Result: no item added (see R698 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD; checked out main and pulled; package re-installed; pytest 464 passed.
- 2026-12-10 R699: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: US Treasury (sovereign) CDS spread changes -> next-day EUR/USD; US bank deposit flows (Fed H.8) -> later EUR/USD. Result: no item added (see R699 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD; checked out main and pulled; package re-installed; pytest 464 passed.
- 2026-12-10 R700: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: Brazilian real / LatAm FX overnight moves -> next-day EUR/USD; Japanese life insurers' semiannual investment plans -> EUR/USD. Result: no item added (see R700 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD; checked out main and pulled; package re-installed (statsmodels); pytest 464 passed.
- 2026-12-10 R701: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: RBI FX intervention / Indian rupee moves -> next-day EUR/USD; Korean won overnight (NDF) moves -> next-day EUR/USD. Result: no item added (see R701 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD; checked out main and pulled; package re-installed; pytest 464 passed.
- 2026-12-10 R702: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: HKD weak-side convertibility-undertaking triggers / HKMA intervention -> next-day EUR/USD; Israeli shekel moves (incl. Sunday trading) -> next-day EUR/USD. Result: no item added (see R702 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD; checked out main and reset to origin/main; package re-installed; pytest 464 passed.
- 2026-12-10 R703: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: Eid al-Fitr / Islamic holidays -> EUR/USD; carnival holidays (Rosenmontag, Brazil) -> EUR/USD. Result: no item added (see R703 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD; checked out main and pulled; package re-installed; pytest 464 passed.
- 2026-12-10 R704: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: Olympic Games / host announcements -> EUR/USD; Chilean peso moves -> next-day EUR/USD. Result: no item added (see R704 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD; checked out main and pulled; pytest 464 passed.
- 2026-12-10 R705: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: Scandinavian (SEK/NOK) moves -> next-period EUR/USD; NZD Asian-morning moves -> EUR/USD London session. Result: no item added (see R705 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD; checked out main and pulled; package re-installed (statsmodels missing); pytest 464 passed.
- 2026-12-10 R706: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: MAS (Singapore) monetary-policy statements -> next-day EUR/USD; Bank Indonesia FX intervention / rupiah moves -> next-day EUR/USD. Result: no item added (see R706 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD; checked out main and pulled; package re-installed; pytest 464 passed.
- 2026-12-10 R707: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: Malaysian ringgit / BNM intervention -> next-day EUR/USD; crude palm oil prices -> next-day EUR/USD. Result: no item added (see R707 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD; checked out main and pulled.
- 2026-12-10 R708: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: Czech koruna / CNB interventions -> next-day EUR/USD; Indian equity (Sensex) returns -> EUR/USD. Result: no item added (see R708 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials.
- 2026-12-11 R709: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: European automaker stock returns -> next-day EUR/USD; European defence-stock returns -> EUR/USD. Result: no item added (see R709 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials.
- 2026-12-11 R710: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: Brent-WTI spread -> next-day EUR/USD; Taiwan equity (TAIEX) returns -> next-day EUR/USD. Result: no item added (see R710 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD; checked out main and pulled; package re-installed; pytest 464 passed.
- 2026-12-11 R711: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: Chinese property-developer stress (Evergrande) -> next-day EUR/USD; China total social financing releases -> EUR/USD. Result: no item added (see R711 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD; checked out main and pulled; package re-installed; pytest 464 passed.
- 2026-12-11 R712: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: US gasoline/diesel price changes -> next-day EUR/USD; Cboe equity put/call ratio -> next-day EUR/USD. Result: no item added (see R712 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD; checked out main and pulled; pytest 464 passed.
- 2026-12-11 R713: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: ICE cotton futures returns -> next-day EUR/USD; CME live-cattle futures returns -> next-day EUR/USD. Result: no item added (see R713 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD; checked out main and pulled; package re-installed.
- 2026-12-11 R714: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: Taiwanese life-insurer hedging / Formosa-bond flows -> EUR/USD; Japanese uridashi / Samurai issuance -> EUR/USD. Result: no item added (see R714 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials.
- 2026-12-11 R715: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: LME zinc returns -> next-day EUR/USD; cobalt price changes -> next-day EUR/USD. Result: no item added (see R715 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD; checked out main and pulled; pytest 464 passed.
- 2026-12-11 R716: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: DRAM / memory-chip price changes -> next-day EUR/USD; SONIA / sterling money-market rate changes -> next-day EUR/USD. Result: no item added (see R716 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD; checked out main and pulled; package re-installed; pytest 464 passed.
- 2026-12-11 R717: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: Kansas City Fed LMCI release -> EUR/USD; sunshine / weather mood -> EUR/USD. Result: no item added (see R717 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD; checked out main and pulled; package re-installed; pytest 464 passed.
- 2026-12-11 R718: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: August / European summer-holiday seasonality -> EUR/USD; Boxing Day / late-December thin liquidity -> EUR/USD. Result: no item added (see R718 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD; checked out main and pulled; package re-installed; pytest 464 passed.
- 2026-12-11 R719: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: Russian rouble shocks -> next-day EUR/USD; euro covered-bond (Pfandbrief) issuance -> EUR/USD. Result: no item added (see R719 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD; checked out main and pulled; pytest 464 passed.
- 2026-12-11 R720: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: European football results -> next-day EUR/USD; US hurricane landfall -> next-day EUR/USD. Result: no item added (see R720 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD; checked out main and pulled; pytest 464 passed.
- 2026-12-11 R721: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: LME tin price changes -> next-day EUR/USD; Euronext rapeseed / ICE canola futures -> next-day EUR/USD. Result: no item added (see R721 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD; checked out main and pulled; pytest 464 passed.
- 2026-12-11 R722: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: Ibovespa returns -> next-day EUR/USD; Tel Aviv equities / shekel -> next-day EUR/USD. Result: no item added (see R722 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD; checked out main and pulled; pytest 464 passed.
- 2026-12-11 R723: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: South African rand moves -> next-day EUR/USD; Mexican peso moves -> next-day EUR/USD. Result: no item added (see R723 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD; checked out main and fast-forwarded.
- 2026-12-11 R724: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: Thai baht moves -> next-day EUR/USD; Colombian peso / Peruvian sol moves -> next-day EUR/USD. Result: no item added (see R724 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD; checked out main and pulled; pytest 464 passed.
- 2026-12-11 R725: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: Turkish lira moves -> next-day EUR/USD; Argentine peso shocks -> next-day EUR/USD. Result: no item added (see R725 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD; checked out main and pulled; statsmodels re-installed for pytest.
- 2026-12-11 R726: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: Vietnamese dong / SBV reference-rate moves -> next-day EUR/USD; Egyptian pound devaluations -> EUR/USD. Result: no item added (see R726 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD; checked out main and pulled; pytest 464 passed.
- 2026-12-11 R727: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: El Niño / ENSO -> EUR/USD; Danish krone / DN intervention -> next-day EUR/USD. Result: no item added (see R727 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD; checked out main and pulled; pytest 464 passed.
- 2026-12-11 R728: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: Indonesian rupiah -> next-day EUR/USD; Nigerian naira devaluations -> EUR/USD. Result: no item added (see R728 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD; checked out main and fast-forwarded; statsmodels re-installed; pytest 464 passed.
- 2026-12-11 R729: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: Moroccan dirham (basket peg) -> next-day EUR/USD; Romanian leu / NBR intervention -> next-day EUR/USD. Result: no item added (see R729 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD; checked out main (up to date); pytest 464 passed.
- 2026-12-11 R730: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: Hungarian forint moves -> next-day EUR/USD; Kazakh tenge moves -> next-day EUR/USD. Result: no item added (see R730 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD; checked out main (up to date); pytest 464 passed.
- 2026-12-11 R731: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: Icelandic krona moves -> next-day EUR/USD; Bulgarian lev / euro accession -> EUR/USD. Result: no item added (see R731 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone on main (up to date); pytest 464 passed.
- 2026-12-11 R732: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: Serbian dinar moves -> next-day EUR/USD; Ukrainian hryvnia shocks -> next-day EUR/USD. Result: no item added (see R732 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD; checked out main (up to date); statsmodels re-installed via pip install -e; pytest 464 passed.
- 2026-12-12 R733: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: Norwegian krone moves -> next-day EUR/USD; Croatian kuna / HNB intervention -> next-day EUR/USD. Result: no item added (see R733 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD; checked out main and fast-forwarded; pip install -e; pytest 464 passed.
- 2026-12-12 R734: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: Pakistani rupee moves -> next-day EUR/USD; Saudi riyal forward points / peg pressure -> next-day EUR/USD. Result: no item added (see R734 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD; checked out main (up to date); pip install -e; pytest 464 passed.
- 2026-12-12 R735: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: Kenyan shilling moves -> next-day EUR/USD; Ghanaian cedi depreciation -> next-day EUR/USD. Result: no item added (see R735 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD; checked out main (up to date); pytest 464 passed.
- 2026-12-12 R736: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: Tunisian dinar basket moves -> next-day EUR/USD; Sri Lankan rupee moves -> next-day EUR/USD. Result: no item added (see R736 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD; checked out main and fast-forwarded; pip install -e; pytest 464 passed.
- 2026-12-12 R737: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: Georgian lari moves -> next-day EUR/USD; Bangladeshi taka moves -> next-day EUR/USD. Result: no item added (see R737 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD; checked out main and fast-forwarded; pip install -e; pytest 464 passed.
- 2026-12-12 R738: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: Mongolian togrog moves -> next-day EUR/USD; Jordanian dinar peg pressure -> next-day EUR/USD. Result: no item added (see R738 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD; checked out main and fast-forwarded; pytest 464 passed.
- 2026-12-12 R739: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: Albanian lek moves -> next-day EUR/USD; Armenian dram moves -> next-day EUR/USD. Result: no item added (see R739 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD; checked out main and fast-forwarded; pytest 464 passed.
- 2026-12-12 R740: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: Moldovan leu moves -> next-day EUR/USD; Bosnian convertible mark / currency-board pressure -> next-day EUR/USD. Result: no item added (see R740 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD; checked out main and fast-forwarded; pip install -e; pytest 464 passed.
- 2026-12-12 R741: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: Mauritian rupee moves -> next-day EUR/USD; Namibian dollar moves -> next-day EUR/USD. Result: no item added (see R741 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD; checked out main and fast-forwarded; pip install -e; pytest 464 passed.
- 2026-12-12 R742: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: Paraguayan guarani moves -> next-day EUR/USD; Bolivian boliviano peg pressure -> next-day EUR/USD. Result: no item added (see R742 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD; checked out main and fast-forwarded; pip install -e; pytest 464 passed.
- 2026-12-12 R743: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: Jamaican dollar moves -> next-day EUR/USD; Dominican peso moves -> next-day EUR/USD. Result: no item added (see R743 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: pip install -e (statsmodels was missing); pytest 464 passed.
- 2026-12-12 R744: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: Ethiopian birr moves -> next-day EUR/USD; Macedonian denar moves -> next-day EUR/USD. Result: no item added (see R744 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD; checked out main and fast-forwarded; pip install -e; pytest 464 passed.
- 2026-12-12 R745: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: Azerbaijani manat moves -> next-day EUR/USD; Nepalese rupee moves -> next-day EUR/USD. Result: no item added (see R745 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD; checked out main and fast-forwarded; pytest 464 passed.
- 2026-12-12 R746: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: Honduran lempira moves -> next-day EUR/USD; Guatemalan quetzal moves -> next-day EUR/USD. Result: no item added (see R746 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD; checked out main and fast-forwarded; pip install -e; pytest 464 passed.
- 2026-12-12 R747: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: Lebanese pound moves -> next-day EUR/USD; Uzbek som moves -> next-day EUR/USD. Result: no item added (see R747 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD; checked out main and fast-forwarded; pip install -e; pytest 464 passed.
- 2026-12-12 R748: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: Cambodian riel moves -> next-day EUR/USD; Malagasy ariary moves -> next-day EUR/USD. Result: no item added (see R748 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD; checked out main and fast-forwarded; pytest 464 passed.
- 2026-12-12 R749: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: Fijian dollar moves -> next-day EUR/USD; Mozambican metical moves -> next-day EUR/USD. Result: no item added (see R749 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD; checked out main and fast-forwarded; pip install -e; pytest 464 passed.
- 2026-12-12 R750: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: Rwandan franc moves -> next-day EUR/USD; Ugandan shilling moves -> next-day EUR/USD. Result: no item added (see R750 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: pip install -e (statsmodels missing); pytest 464 passed.
- 2026-12-12 R751: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: Eswatini lilangeni moves -> next-day EUR/USD; Gambian dalasi moves -> next-day EUR/USD. Result: no item added (see R751 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD; checked out main; pip install -e; pytest 464 passed.
- 2026-12-12 R752: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: Sierra Leonean leone moves -> next-day EUR/USD; Lao kip moves -> next-day EUR/USD. Result: no item added (see R752 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD; checked out main and fast-forwarded; pip install -e; pytest 464 passed.
- 2026-12-12 R753: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: Belize dollar moves -> next-day EUR/USD; Maldivian rufiyaa moves -> next-day EUR/USD. Result: no item added (see R753 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD; checked out main and fast-forwarded; pip install -e; pytest 464 passed.
- 2026-12-12 R754: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: Bahraini dinar moves -> next-day EUR/USD; Myanmar kyat moves -> next-day EUR/USD. Result: no item added (see R754 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD; checked out main and fast-forwarded; pip install -e; pytest 464 passed.
- 2026-12-12 R755: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: Bhutanese ngultrum moves -> next-day EUR/USD; Aruban florin moves -> next-day EUR/USD. Result: no item added (see R755 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD; checked out main and fast-forwarded; pytest 464 passed.
- 2026-12-12 R756: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: Tongan pa'anga moves -> next-day EUR/USD; Djiboutian franc moves -> next-day EUR/USD. Result: no item added (see R756 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD; checked out main and fast-forwarded; pip install -e; pytest 464 passed.
- 2026-12-13 R757: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: Samoan tala moves -> next-day EUR/USD; Macanese pataca moves -> next-day EUR/USD. Result: no item added (see R757 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD; checked out main and fast-forwarded; pytest 464 passed.
- 2026-12-13 R758: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: Netherlands Antillean guilder moves -> next-day EUR/USD; Haitian gourde moves -> next-day EUR/USD. Result: no item added (see R758 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD; checked out main and reset to origin/main; pip install -e; pytest 464 passed.
- 2026-12-13 R759: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: Comorian franc moves -> next-day EUR/USD; Burundian franc moves -> next-day EUR/USD. Result: no item added (see R759 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD; checked out main tracking origin/main; pip install -e; pytest 464 passed.
- 2026-12-13 R760: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: Mongolian tugrik moves -> next-day EUR/USD; Papua New Guinea kina moves -> next-day EUR/USD. Result: no item added (see R760 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD; checked out main and fast-forwarded; pip install -e; pytest 464 passed.
- 2026-12-13 R761: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: Angolan kwanza moves -> next-day EUR/USD; Libyan dinar moves -> next-day EUR/USD. Result: no item added (see R761 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD; checked out main and fast-forwarded; pip install -e; pytest 464 passed.
- 2026-12-13 R762: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: Turkmen manat moves -> next-day EUR/USD; Eritrean nakfa moves -> next-day EUR/USD. Result: no item added (see R762 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD; checked out main and fast-forwarded; pip install -e; pytest 464 passed.
- 2026-12-13 R763: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: Vanuatu vatu moves -> next-day EUR/USD; Liberian dollar moves -> next-day EUR/USD. Result: no item added (see R763 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD; checked out main and fast-forwarded; pytest 464 passed.
- 2026-12-13 R764: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: Solomon Islands dollar moves -> next-day EUR/USD; Somali shilling moves -> next-day EUR/USD. Result: no item added (see R764 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD; checked out main tracking origin/main; pip install -e; pytest 464 passed.
- 2026-12-13 R765: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: Lesotho loti moves -> next-day EUR/USD; Sao Tome dobra moves -> next-day EUR/USD. Result: no item added (see R765 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD; checked out main and fast-forwarded; pip install -e; pytest 464 passed.
- 2026-12-13 R766: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: CFP franc moves -> next-day EUR/USD; Cayman Islands dollar moves -> next-day EUR/USD. Result: no item added (see R766 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD; checked out main and fast-forwarded; pytest 464 passed.
- 2026-12-13 R767: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: East Caribbean dollar moves -> next-day EUR/USD; Qatari riyal moves -> next-day EUR/USD. Result: no item added (see R767 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD; checked out main (up to date); pip install -e re-run; pytest 464 passed.
- 2026-12-13 R768: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: Bermudian dollar moves -> next-day EUR/USD; Falkland Islands pound moves -> next-day EUR/USD. Result: no item added (see R768 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD and behind; checked out main and pulled; statsmodels was missing (3 test failures), pip install -e ".[dev]" re-run; pytest 464 passed.
- 2026-12-13 R769: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: Guyanese dollar moves -> next-day EUR/USD; Yemeni rial moves -> next-day EUR/USD. Result: no item added (see R769 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD; checked out main (up to date); pip install -e re-run; pytest 464 passed.
- 2026-12-13 R770: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: Sudanese pound moves -> next-day EUR/USD; Nicaraguan cordoba moves -> next-day EUR/USD. Result: no item added (see R770 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD and behind; checked out main and pulled; pip install -e re-run; pytest 464 passed.
- 2026-12-13 R771: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: Bahamian dollar moves -> next-day EUR/USD; Mauritanian ouguiya moves -> next-day EUR/USD. Result: no item added (see R771 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD and behind; checked out main and pulled; pytest 464 passed.
- 2026-12-13 R772: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: Iraqi dinar moves -> next-day EUR/USD; Congolese franc moves -> next-day EUR/USD. Result: no item added (see R772 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD and behind; checked out main and pulled; pip install -e re-run; pytest 464 passed.
- 2026-12-13 R773: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: Afghan afghani moves -> next-day EUR/USD; Syrian pound moves -> next-day EUR/USD. Result: no item added (see R773 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. Housekeeping: clone was on detached HEAD and behind; checked out main and pulled; pip install -e re-run; pytest 464 passed.
- 2026-12-16 R774: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angle: newly published 2026 EUR/USD predictability evidence, chosen because currency-by-currency angles have near-zero expected yield. Result: no item added (see R774 refill note). Backlog header trial total corrected 270 -> 271 (262 dev + 9 val). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials. pytest 464 passed.
- 2026-12-16 R775: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angle: release-calendar source for B6/B12, chosen because it could unblock a pre-registered test while new-literature angles are exhausted. Result: candidate source for B12 found (ZipLime/us-economic-events), not adopted: B12 reserves the source choice for a human. No item added, 0 trials. Option added to the R601 notice in agent_logs/LEADS.md; no separate notification sent.
- 2026-12-16 R776: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: recent intraday EUR/USD predictability papers with costs; 10:00 NY option cut. Result: only already-logged evidence, no item added (see R776 refill note). 0 trials. The R601 PIPELINE BLOCKED notice and the R775 B12 data-source question still await a human decision; not resent. pytest 464 passed.
- 2026-12-16 R777: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: weekend 24/7 perpetuals -> Monday EUR/USD open (new to the repo); lagged yield differential -> EUR/USD (re-check). Result: no FX evidence found, no item added (see R777 refill note). 0 trials. The R601 PIPELINE BLOCKED notice and the R775 B12 data-source question still await a human decision; not resent. Clone was on detached HEAD; checked out main. pytest 464 passed.
- 2026-12-16 R778: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: turn-of-year seasonality (re-check); intraday order flow / cross-currency lead-lag. Result: one new paper logged, evidence against lead-lag, no item added (see R778 refill note). 0 trials. The R601 PIPELINE BLOCKED notice and the R775 B12 data-source question still await a human decision; not resent. Clone was on detached HEAD; checked out main. pytest 464 passed.
- 2026-12-16 R779: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: same-time-of-day periodicity; semivariance / signed jumps (both re-checks). Result: one new thesis logged, evidence of a decayed edge, no item added (see R779 refill note). 0 trials. The R601 PIPELINE BLOCKED notice and the R775 B12 data-source question still await a human decision; not resent. Clone was on detached HEAD; checked out main. pytest 464 passed.
- 2026-12-16 R779 correction: Pombo (2022) was not new; it was already opened and assessed in R134 (research/backlog.md, R134 refill note). R779 therefore found no new evidence. Outcome unchanged: no item added, 0 trials.
- 2026-12-16 R780: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: currency-futures expiry/roll; LLM news sentiment (both re-checks). Result: no new evidence, no item added (see R780 refill note). 0 trials. The R601 PIPELINE BLOCKED notice and the R775 B12 data-source question still await a human decision; not resent. pytest 464 passed.
- 2026-12-16 R781: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: Treasury coupon settlement days; TIC portfolio flows. Result: no new evidence, no item added (see R781 refill note). 0 trials. The R601 PIPELINE BLOCKED notice and the R775 B12 data-source question still await a human decision; not resent. Clone was on detached HEAD; checked out main. pytest 464 passed.
- 2026-12-16 R782: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: LLM news sentiment follow-up (arXiv 2510.26228); post-ECB-press-conference drift; EUR crosses leading EUR/USD. Result: no item added (see R782 refill note). The one-time PIPELINE BLOCKED notice (R601) still awaits a human decision; not resent. 0 trials.
- 2026-12-16 R783: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: time-series foundation models; path signatures / path dependence (both re-checks of unopened hits). Result: one new paper logged, a null for EUR/USD at daily/weekly horizons, no item added (see R783 refill note). 0 trials. The R601 PIPELINE BLOCKED notice and the R775 B12 data-source question still await a human decision; not resent. Clone was on detached HEAD; checked out main. pytest 464 passed.
- 2026-12-16 R784: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: order imbalance / dealer option hedging; central bank communication. Result: one new thesis logged (pooled, proprietary data), no item added (see R784 refill note). 0 trials. The R601 PIPELINE BLOCKED notice and the R775 B12 data-source question still await a human decision; not resent. Clone was on detached HEAD; checked out main. pytest 464 passed.
- 2026-12-16 R785: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: cross-currency basis; liquidity provision / illiquidity (both re-checks). Result: no new EUR/USD evidence, no item added (see R785 refill note). 0 trials. The R601 PIPELINE BLOCKED notice and the R775 B12 data-source question still await a human decision; not resent. Clone was on detached HEAD; checked out main. pytest 464 passed.
- 2026-12-16 R786: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: prediction markets; US tariff announcements (both re-checks for new 2026 papers). Result: two new papers logged, neither with EUR/USD return evidence, no item added (see R786 refill note). 0 trials. The R601 PIPELINE BLOCKED notice and the R775 B12 data-source question still await a human decision; not resent. Clone was on detached HEAD; checked out main. pytest 464 passed.
- 2026-12-16 R787: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: currency-hedged ETF flows; natural gas / TTF shocks (both re-checks). Result: one new paper logged (pooled, commercial data), no item added (see R787 refill note). 0 trials. The R601 PIPELINE BLOCKED notice and the R775 B12 data-source question still await a human decision; not resent. Clone was on detached HEAD; checked out main. pytest 464 passed.
- 2026-12-16 R788: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: foreign-currency bond issuance; central bank swap lines (both re-checks). Result: two new papers logged (FX-swap pricing, no spot result seen), no item added (see R788 refill note). 0 trials. The R601 PIPELINE BLOCKED notice and the R775 B12 data-source question still await a human decision; not resent. Clone was on detached HEAD; checked out main. pytest 464 passed.
- 2026-12-16 R789: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: dividend / repatriation flows; new 2026 EUR/USD predictability papers (both re-checks). Result: two new web sources logged, neither usable, no item added (see R789 refill note). 0 trials. The R601 PIPELINE BLOCKED notice and the R775 B12 data-source question still await a human decision; not resent. Clone was on detached HEAD; checked out main. pytest 464 passed.
- 2026-12-16 R790: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: T+1 settlement; stablecoin flows (re-checks); dealer internalisation / inventory. Result: one new theory paper logged, no item added (see R790 refill note). 0 trials. The R601 PIPELINE BLOCKED notice and the R775 B12 data-source question still await a human decision; not resent. Clone was on detached HEAD; checked out main. pytest 464 passed.
- 2026-12-16 R791: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: aggregate earnings announcements (re-check); rough volatility / fractional models. Result: two previously unread papers logged, no item added (see R791 refill note). 0 trials. The R601 PIPELINE BLOCKED notice and the R775 B12 data-source question still await a human decision; not resent. Clone was on detached HEAD; checked out main. pytest 464 passed.
- 2026-12-17 R792: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: EU carbon prices; path signatures / topological methods (both re-checks); macro data revisions. Result: two new papers logged, no item added (see R792 refill note). 0 trials. The R601 PIPELINE BLOCKED notice and the R775 B12 data-source question still await a human decision; not resent. Clone was on detached HEAD; checked out main. pytest 464 passed.
- 2026-12-17 R793: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: realized skewness / signed jumps; new 2026 intraday EUR/USD predictability papers (both re-checks). Result: one new paper logged, no item added (see R793 refill note). 0 trials. The R601 PIPELINE BLOCKED notice and the R775 B12 data-source question still await a human decision; not resent. Clone was on detached HEAD; checked out main. pytest 464 passed.
- 2026-12-17 R794: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: public holidays; daylight-saving changes; volatility-conditioned predictability; entropy / Benford measures (all re-checks). Result: one new paper and one broker page logged, no item added (see R794 refill note). 0 trials. The R601 PIPELINE BLOCKED notice and the R775 B12 data-source question still await a human decision; not resent. Clone was on detached HEAD; checked out main. pytest 464 passed.
- 2026-12-17 R795: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: reserve rebalancing; commodity-index lag; dealer leverage (re-check). Result: no item added; R627 entry on IFDP 1262 corrected by a new dated entry (EUR/USD is reported separately, but monthly, about 71 dev / 29 val observations, below the SPEC 6 val minimum; see R795 refill note). 0 trials. The R601 PIPELINE BLOCKED notice and the R775 B12 data-source question still await a human decision; not resent. Clone was on detached HEAD; checked out main. pytest 464 passed.
- 2026-12-17 R796: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: retail / speculative positioning; cointegration pairs (both re-checks). Result: one new commentary source logged, no item added (see R796 refill note). 0 trials. The R601 PIPELINE BLOCKED notice and the R775 B12 data-source question still await a human decision; not resent. Clone was on detached HEAD; checked out main. pytest 464 passed.
- 2026-12-17 R797: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: previous-day high/low rules; time-series foundation models (re-check). Result: one new slide deck logged, no item added (see R797 refill note). 0 trials. The R601 PIPELINE BLOCKED notice and the R775 B12 data-source question still await a human decision; not resent. Clone was on detached HEAD; checked out main. pytest 464 passed.
- 2026-12-17 R798: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: credit-index / CDS spreads; Treasury implied volatility (both re-checks). Result: no item added (see R798 refill note). 0 trials. The R601 PIPELINE BLOCKED notice and the R775 B12 data-source question still await a human decision; not resent. Clone was on detached HEAD; checked out main. pytest 464 passed.
- 2026-12-17 R799: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: FX volume reversal; euro-area sovereign auctions (both re-checks). Result: no item added (see R799 refill note). 0 trials. The R601 PIPELINE BLOCKED notice and the R775 B12 data-source question still await a human decision; not resent. Clone was on detached HEAD; checked out main. pytest 464 passed.
- 2026-12-17 R800: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: terms of trade; GDP nowcast / relative growth (the second a re-check of R258). Result: no item added (see R800 refill note). 0 trials. The R601 PIPELINE BLOCKED notice and the R775 B12 data-source question still await a human decision; not resent. Clone was on detached HEAD; checked out main. pytest 464 passed.
- 2026-12-17 R801: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: 2026 intraday EUR/USD predictability; quarter-end balance-sheet effects (both re-checks). Result: one new practitioner paper logged, no item added (see R801 refill note). 0 trials. The R601 PIPELINE BLOCKED notice and the R775 B12 data-source question still await a human decision; not resent. Clone was on detached HEAD; checked out main. pytest 464 passed.
- 2026-12-17 R802: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: triangular / cross-rate information; stop-loss clustering (both re-checks). Result: two new sources logged, no item added (see R802 refill note). 0 trials. The R601 PIPELINE BLOCKED notice and the R775 B12 data-source question still await a human decision; not resent. Clone was on detached HEAD; checked out main. pytest 464 passed.
- 2026-12-17 R803: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: opening-range breakout; variance ratio / mean reversion; futures basis (all re-checks). Result: one new source and one supplement logged, no item added (see R803 refill note). 0 trials. The R601 PIPELINE BLOCKED notice and the R775 B12 data-source question still await a human decision; not resent. Clone was on detached HEAD; checked out main. pytest 464 passed.
- 2026-12-17 R804: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: intraday chart patterns; central bank speech tone (both re-checks). Result: one new source and one supplement logged, no item added (see R804 refill note). 0 trials. The R601 PIPELINE BLOCKED notice and the R775 B12 data-source question still await a human decision; not resent. Clone was on detached HEAD; checked out main. pytest 464 passed.
- 2026-12-17 R805: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: US tax dates; leveraged / hedged fund rebalancing (both re-checks). Result: one supplement logged, no item added (see R805 refill note). 0 trials. The R601 PIPELINE BLOCKED notice and the R775 B12 data-source question still await a human decision; not resent. Clone was on detached HEAD; checked out main. pytest 464 passed.
- 2026-12-17 R806: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: post-ECB-press-conference drift; option-expiry pinning (both re-checks). Result: two new sources logged, no item added (see R806 refill note). 0 trials. The R601 PIPELINE BLOCKED notice and the R775 B12 data-source question still await a human decision; not resent. Clone was on detached HEAD; checked out main. pytest 464 passed.
- 2026-12-17 R807: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: prediction-market prices; natural gas / TTF (both re-checks). Result: two new sources logged, no item added (see R807 refill note). 0 trials. The R601 PIPELINE BLOCKED notice and the R775 B12 data-source question still await a human decision; not resent. Clone was on detached HEAD; checked out main. pytest 464 passed.
- 2026-12-17 R808: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: post-news momentum / reversal; liquidity state and order flow (both re-checks). Result: one new source logged, no item added (see R808 refill note). 0 trials. The R601 PIPELINE BLOCKED notice and the R775 B12 data-source question still await a human decision; not resent. Clone was on detached HEAD; checked out main. pytest 464 passed.
- 2026-12-17 R809: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: FX correlation risk (re-check); bid-ask spread as a direction predictor. Result: one new source logged, no item added (see R809 refill note). 0 trials. The R601 PIPELINE BLOCKED notice and the R775 B12 data-source question still await a human decision; not resent. Clone was on detached HEAD; checked out main. pytest 464 passed.
- 2026-12-17 R810: Actions idle (last run 44712462069, recorded as E052); no backlog item ready -> refill pass (protocol step 4). Angles: directional change / intrinsic time; transfer entropy / lagged information flow. Result: B66 added as `ready` (0.1% directional-change overshoot fade, dev) with B66v parked behind it. Why: signed, causal, EUR/USD-specific published rule, testable on existing bars with a large sample; the R480 remark that this family was already covered was wrong (no entry or test found). Prior is low: published result is gross of costs. Next run: pre-register B66 as E053. 0 trials. Clone was on detached HEAD; checked out main. pytest 464 passed.
- 2026-12-17 R811: Actions idle (last run 44712462069, recorded as E052); top `ready` item B66 -> pre-registered as E053 (protocol step 3). Why: only ready item; signed, causal, EUR/USD-specific published rule on existing bars with a large expected sample. Rule and parameters unchanged from the R810 draft; details fixed before data: no delay limit on the exit fill, exits kept in the roll window, same-bar exit and entry is not an overlap. Queued on research-batch, dev only. 0 trials until it runs. Clone was on detached HEAD; checked out main. pytest 478 passed.
- 2026-12-17 R812: run 50139002963 (E053) failed at "Download any missing raw data"; ingest and the batch never ran, so no E053 result exists and no trial is used. Cause: the Actions raw-data cache was gone ("Cache not found"; last batch 2026-11-20, GitHub drops caches unused for 7 days) and the fresh Dukascopy download was refused with HTTP 403. Per the R024 lesson a 403 is a stop: no retry, no user-agent, proxy or tool-version workaround. Fix: research-batch now restores this repo's own `eurusd-m1-parquet` artifact (E001 run 42391610826, created 2026-11-07, expires 2027-02-05) and `scripts/verify_dataset.py` fails the run unless every figure equals the recorded quality report. Workflow token gains `actions: read` for that. E053 rule, code and command unchanged; re-queued. First broken run, so no pipeline notice. Open: a durable data copy is needed before 2027-02-05.
- 2026-12-17 R813: run 50150494725 (E053) completed; outputs (commit 2f58da6) were unrecorded -> collect (protocol priority 1). Applied the pre-registered B66 rule exactly: mean +0.605 pips is below the 1-pip bar with CI lower > 0 -> WEAK. B66 `done`; B66v closed unearned, 0 trials (only SIGNAL earns val). Not a lead: no SIGNAL and net negative at costs x1.5. Trials dev 263, val 9, total 272. The data-step fix from R812 worked; a durable data copy is still needed before 2027-02-05. Clone was on detached HEAD; checked out main. pytest 481 passed.
- 2026-12-17 R814: Actions idle (last run 50150494725, recorded as E053); no backlog item ready -> refill pass (protocol step 4). Angles: genetic programming; threshold autoregression; sign-sequence patterns; fuzzy logic. Result: eight new papers logged, no item added. Why: the only signed EUR/USD candidate (1-minute moving-average crossover, Gradojevic-Gencay 2013) trades about 60 times a day on a random walk, so costs rule out a lead before any data is used; a trial would only add to the multiple-testing count. This falls short of the protocol's "add 2-3 items"; padding the queue was judged worse. 0 trials. The R601 PIPELINE BLOCKED notice and the R775 B12 data-source question still await a human decision; not resent. A durable data copy is still needed before 2027-02-05. Clone was on detached HEAD; checked out main. pytest 481 passed.
- 2026-12-17 R815: Actions idle (last run 50150494725, recorded as E053); no backlog item ready -> refill pass (protocol step 4). Angles: herding; first-passage time; mixed frequency (MIDAS); functional time series; two re-checks. Result: four new sources logged, no item added. Why: none gives a signed, lagged EUR/USD rule that survives costs; the only EUR/USD candidate (Sokolovski 2011, already logged) fails its own break-even cost test. This falls short of the protocol's "add 2-3 items"; padding the queue was judged worse. 0 trials. The R601 PIPELINE BLOCKED notice and the R775 B12 data-source question still await a human decision; not resent. A durable data copy is still needed before 2027-02-05. Clone was on detached HEAD; checked out main. pytest 481 passed.
- 2026-12-18 R816: Actions idle (last run 50150494725, recorded as E053); no backlog item ready -> refill pass (protocol step 4). Angles: motif / pattern matching; extreme returns; visibility graph and SVM; adaptive markets. Result: sources logged, no item added. Why: the only new signed EUR/USD rule (fade the last hourly return) has a published gross effect far below the fixed 1-pip bar, so it cannot return SIGNAL; a trial would only add to the multiple-testing count. This falls short of the protocol's "add 2-3 items"; padding the queue was judged worse. 0 trials. The R601 PIPELINE BLOCKED notice and the R775 B12 data-source question still await a human decision; not resent. A durable data copy is still needed before 2027-02-05. Clone was on detached HEAD; checked out main. pytest 481 passed.
- 2026-12-18 R817: Actions idle (last run 50150494725, recorded as E053); no backlog item ready -> refill pass (protocol step 4). Angles: network momentum; reinforcement learning; cross-rate / dollar-factor reversion; range contraction; trade durations; evening low-liquidity reversal. Result: sources logged, no item added. Why: none gives a signed, lagged EUR/USD rule with a published effect above the fixed 1-pip bar; several are null or negative after costs. This falls short of the protocol's "add 2-3 items"; padding the queue was judged worse. 0 trials. The R601 PIPELINE BLOCKED notice and the R775 B12 data-source question still await a human decision; not resent. A durable data copy is still needed before 2027-02-05. Clone was on detached HEAD; checked out main. pytest 481 passed.
- 2026-12-18 R818: Actions idle (last run 50150494725, recorded as E053); no backlog item ready -> refill pass (protocol step 4). Angles: large language model / news signals; graph neural networks; change-point rules; recent intraday predictability. Result: sources logged, no item added. Why: none gives a signed, lagged, fixed EUR/USD rule with a credible effect above the fixed 1-pip bar. This falls short of the protocol's "add 2-3 items"; padding the queue was judged worse. One replication page opened covers 2021-2026, overlapping the locked OOS dates; logged as not usable for item selection. 0 trials. The R601 PIPELINE BLOCKED notice and the R775 B12 data-source question still await a human decision; not resent. A durable data copy is still needed before 2027-02-05. Clone was on detached HEAD; checked out main. pytest 481 passed.
- 2026-12-18 R819: Actions idle (last run 50150494725, recorded as E053); no backlog item ready -> refill pass (protocol step 4). Angles: bond futures lead-lag; forecast disagreement; sign prediction from volatility / skewness; high-low cointegration. Result: sources logged, no item added. Why: the only daily EUR/USD directional result is about 1.2 bp a day gross, too small to detect on dev; the rest have no signed short-horizon EUR/USD rule. This falls short of the protocol's "add 2-3 items"; padding the queue was judged worse. 0 trials. The R601 PIPELINE BLOCKED notice and the R775 B12 data-source question still await a human decision; not resent. A durable data copy is still needed before 2027-02-05. Clone was on detached HEAD; checked out main. pytest 481 passed.
- 2026-12-18 R820: Actions idle (last run 50150494725, recorded as E053); no backlog item ready -> refill pass (protocol step 4). Angles: log-periodic bubbles; quantile autoregression; volatility-managed positions; index rebalancing; lagged intraday autocorrelation. Result: sources logged, no item added. Why: the only EUR/USD-specific new source (Kuck-Maderitsch 2019) was readable as an abstract only, with no effect size, threshold or costs, so no rule can be taken from it. This falls short of the protocol's "add 2-3 items"; padding the queue was judged worse. 0 trials. The R601 PIPELINE BLOCKED notice and the R775 B12 data-source question still await a human decision; not resent. A durable data copy is still needed before 2027-02-05. Clone was on detached HEAD; checked out main. pytest 481 passed.
- 2026-12-18 R821: Actions idle (last run 50150494725, recorded as E053); no backlog item ready -> refill pass (protocol step 4). Angles: Kuck-Maderitsch 2019 full text; nearest-neighbour forecasts; geopolitical risk; copula serial dependence. Result: sources logged, no item added. Why: nothing opened gives a signed, lagged, fixed EUR/USD rule with an effect size and costs. This falls short of the protocol's "add 2-3 items"; padding the queue was judged worse. 0 trials. The R601 PIPELINE BLOCKED notice and the R775 B12 data-source question still await a human decision; not resent. A durable data copy is still needed before 2027-02-05. Clone was on detached HEAD; checked out main. pytest 481 passed.
- 2026-12-18 R822: Actions idle (last run 50150494725, recorded as E053); no backlog item ready -> refill pass (protocol step 4). Angles: first / last half-hour momentum; evolutionary algorithms and echo state networks; signed semivariance and jumps; take-profit / stop-loss exits. Result: sources logged, no item added. Why: the only EUR/USD rule with a reported profit (eScholarship dissertation) uses data to June 2024, overlapping the locked OOS dates, and has no held-out or significance test; it must not inform item selection. This falls short of the protocol's "add 2-3 items"; padding the queue was judged worse. 0 trials. The R601 PIPELINE BLOCKED notice and the R775 B12 data-source question still await a human decision; not resent. A durable data copy is still needed before 2027-02-05. Clone was on detached HEAD; checked out main. pytest 481 passed.
- 2026-12-18 R823: Actions idle (last run 50150494725, recorded as E053); no backlog item ready -> refill pass (protocol step 4). Angles: limit-order-book imbalance; pre-release drift; intraday chart patterns; rough volatility / tail risk. Result: sources logged, no item added. Why: the only EUR/USD rule with per-trade effects (5-minute chart patterns, already logged) is below its authors' own cost estimate; the rest have no tradable EUR/USD direction rule. This falls short of the protocol's "add 2-3 items"; padding the queue was judged worse. 0 trials. The R601 PIPELINE BLOCKED notice and the R775 B12 data-source question still await a human decision; not resent. A durable data copy is still needed before 2027-02-05. Clone was on detached HEAD; checked out main. add_repo was not available in this session; the existing clone was used. pytest 481 passed.
- 2026-12-18 R824: Actions idle (last run 50150494725, recorded as E053); no backlog item ready -> refill pass (protocol step 4). Angles: wavelets / empirical mode decomposition; Kalman-filter trend rules; Fed speeches; intraday Bollinger reversion. Result: sources logged, no item added. Why: nothing opened gives a signed, lagged, fixed EUR/USD rule that survives costs. This falls short of the protocol's "add 2-3 items"; padding the queue was judged worse. 0 trials. The R601 PIPELINE BLOCKED notice and the R775 B12 data-source question still await a human decision; not resent. A durable data copy is still needed before 2027-02-05. Clone was on detached HEAD; checked out main. add_repo was not available in this session; the existing clone was used. pytest 481 passed.
- 2026-12-18 R825: Actions idle (last run 50150494725, recorded as E053); no backlog item ready -> refill pass (protocol step 4). Angles: triangular / cross-rate adjustment; retail order flow; reversal after volatility spikes; stop-loss clustering. Result: sources logged, no item added. Why: nothing opened gives a signed, lagged, fixed EUR/USD rule testable on 1-minute bid/ask bars. This falls short of the protocol's "add 2-3 items"; padding the queue was judged worse. 0 trials. The R601 PIPELINE BLOCKED notice and the R775 B12 data-source question still await a human decision; not resent. A durable data copy is still needed before 2027-02-05. Clone was on detached HEAD; checked out main. add_repo was not available in this session; the existing clone was used. pytest 481 passed.
- 2026-12-18 R826: Actions idle (last run 50150494725, recorded as E053); no backlog item ready -> refill pass (protocol step 4). Angles: futures speculator positioning; dealer inventory / leverage; fractional integration; option-implied correlation. Result: sources logged, no item added. Why: the only EUR/USD-specific lagged signal (dealer leverage, already logged) is monthly and has too few observations on our blocks. This falls short of the protocol's "add 2-3 items"; padding the queue was judged worse. 0 trials. The R601 PIPELINE BLOCKED notice and the R775 B12 data-source question still await a human decision; not resent. A durable data copy is still needed before 2027-02-05. Clone was on detached HEAD; checked out main. add_repo was not available in this session; the existing clone was used. pytest 481 passed.
- 2026-12-18 R827: Actions idle (last run 50150494725, recorded as E053); no backlog item ready -> refill pass (protocol step 4). Angles: sovereign CDS; FX volume reversal; ETF / fund flows; turn-of-the-month. Result: sources logged, no item added. Why: the only signed, lagged EUR/USD effect found (ETF inflows, already logged) is about 2 bp a day gross and needs data we do not have. This falls short of the protocol's "add 2-3 items"; padding the queue was judged worse. 0 trials. The R601 PIPELINE BLOCKED notice and the R775 B12 data-source question still await a human decision; not resent. A durable data copy is still needed before 2027-02-05. Clone was on detached HEAD; checked out main. add_repo was not available in this session; the existing clone was used. pytest 481 passed.
- 2026-12-18 R828: Actions idle (last run 50150494725, recorded as E053); no backlog item ready -> refill pass (protocol step 4). Angles: ordinal patterns; cross-border M&A flows; equity short selling; transfer entropy; variable-order Markov / compression. Result: sources logged, no item added. Why: nothing opened gives a signed, lagged, fixed EUR/USD rule that survives costs. This falls short of the protocol's "add 2-3 items"; padding the queue was judged worse. 0 trials. The R601 PIPELINE BLOCKED notice and the R775 B12 data-source question still await a human decision; not resent. A durable data copy is still needed before 2027-02-05. Clone was on detached HEAD; checked out main. add_repo was not available in this session; the existing clone was used. pytest 481 passed.
- 2026-12-18 R829: Actions idle (last run 50150494725, recorded as E053); no backlog item ready -> refill pass (protocol step 4). Angles: spread / quote intensity; singular spectrum analysis / matrix profile; time-varying efficiency; same-time-of-day continuation. Result: sources logged, no item added. Why: nothing opened gives a signed, lagged, fixed EUR/USD rule that survives costs on 1-minute bars. This falls short of the protocol's "add 2-3 items"; padding the queue was judged worse. 0 trials. The R601 PIPELINE BLOCKED notice and the R775 B12 data-source question still await a human decision; not resent. A durable data copy is still needed before 2027-02-05. Clone was on detached HEAD; checked out main. add_repo was not available in this session; the existing clone was used. pytest 481 passed.
- 2026-12-18 R830: Actions idle (last run 50150494725, recorded as E053); no backlog item ready -> refill pass (protocol step 4). Angles: genetic programming; corporate bond issuance; breakeven inflation / natural gas; market profile; reinforcement learning / hidden Markov. Result: sources logged, no item added. Why: nothing opened gives a signed, lagged, fixed EUR/USD rule that survives costs. This falls short of the protocol's "add 2-3 items"; padding the queue was judged worse. 0 trials. The R601 PIPELINE BLOCKED notice and the R775 B12 data-source question still await a human decision; not resent. A durable data copy is still needed before 2027-02-05. Clone was on detached HEAD; checked out main. add_repo was not available in this session; the existing clone was used. pytest 481 passed.
- 2026-12-18 R831: Actions idle (last run 50150494725, recorded as E053); no backlog item ready -> refill pass (protocol step 4). Angles: FX scaling laws; commercial paper / funding liquidity; support vector / fuzzy rules; news sentiment. Result: sources logged, no item added. Why: the closest rule (countertrend overshoot) is a variant of E053, and nothing else opened gives a signed, lagged, fixed EUR/USD rule that survives costs. This falls short of the protocol's "add 2-3 items"; padding the queue was judged worse. 0 trials. The R601 PIPELINE BLOCKED notice and the R775 B12 data-source question still await a human decision; not resent. A durable data copy is still needed before 2027-02-05. Clone was on detached HEAD; checked out main. add_repo was not available in this session; the existing clone was used. pytest 481 passed.
- 2026-12-18 R832: Actions idle (last run 50150494725, recorded as E053); no backlog item ready -> refill pass (protocol step 4). Angles: stablecoin flows; daylight saving changes; European natural gas (all re-checks). Result: sources logged, no item added. Why: nothing opened gives a signed, lagged, fixed EUR/USD rule that survives costs. This falls short of the protocol's "add 2-3 items"; padding the queue was judged worse. 0 trials. The R601 PIPELINE BLOCKED notice and the R775 B12 data-source question still await a human decision; not resent. A durable data copy is still needed before 2027-02-05. Clone was on detached HEAD; checked out main. add_repo was not available in this session; the existing clone was used. pytest 481 passed.
- 2026-12-18 R833: Actions idle (last run 50150494725, recorded as E053); no backlog item ready -> refill pass (protocol step 4). Angles: Treasury bill supply; language-model readings of central bank news; option expiry at the NY cut; variance ratio / 1-minute mean reversion. Result: sources logged, no item added. Why: the only explicit EUR/USD rule found (Vanstone) is close to always long with high turnover and had no readable profit or cost figures. This falls short of the protocol's "add 2-3 items"; padding the queue was judged worse. 0 trials. The R601 PIPELINE BLOCKED notice and the R775 B12 data-source question still await a human decision; not resent. A durable data copy is still needed before 2027-02-05. Clone was on detached HEAD; checked out main. add_repo was not available in this session; the existing clone was used. pytest 481 passed (a first run before the dependency install had 3 failures from missing statsmodels).
- 2026-12-18 R834: Actions idle (last run 50150494725, recorded as E053); no backlog item ready -> refill pass (protocol step 4). Angles: sovereign rating changes; carbon allowances; 52-week-high anchoring; recent intraday predictability; venue outages. Result: sources logged, no item added. Why: nothing opened gives a signed, lagged, fixed EUR/USD rule that survives costs. This falls short of the protocol's "add 2-3 items"; padding the queue was judged worse. 0 trials. The R601 PIPELINE BLOCKED notice and the R775 B12 data-source question still await a human decision; not resent. A durable data copy is still needed before 2027-02-05. Clone was on detached HEAD; checked out main. add_repo was not available in this session; the existing clone was used. pytest 481 passed.
- 2026-12-18 R835: Actions idle (last run 50150494725, recorded as E053); no backlog item ready -> refill pass (protocol step 4). Angles: dollar drift before FOMC; GDP nowcasts / growth differentials; pension hedging flows; triangular arbitrage. Result: sources logged, no item added. Why: nothing opened gives a signed, lagged, fixed EUR/USD rule that survives costs. This falls short of the protocol's "add 2-3 items"; padding the queue was judged worse. 0 trials. The R601 PIPELINE BLOCKED notice and the R775 B12 data-source question still await a human decision; not resent. A durable data copy is still needed before 2027-02-05. Clone was on detached HEAD; checked out main. add_repo was not available in this session; the existing clone was used. pytest 481 passed.
- 2026-12-18 R836: Actions idle (last run 50150494725, recorded as E053); no backlog item ready -> refill pass (protocol step 4). Angles: volatility-conditioned autocorrelation; corporate credit spreads; repo specialness; echo state networks / conformal prediction. Result: sources logged, no item added. Why: the only fixed signed rule found (LeBaron 150-day moving average) is old, full-sample and in the slow-trend family already NONE on dev (E019, E050). This falls short of the protocol's "add 2-3 items"; padding the queue was judged worse. 0 trials. The R601 PIPELINE BLOCKED notice and the R775 B12 data-source question still await a human decision; not resent. A durable data copy is still needed before 2027-02-05. Clone was on detached HEAD; checked out main. add_repo was not available in this session; the existing clone was used. pytest 481 passed.
- 2026-12-18 R837: Actions idle (last run 50150494725, recorded as E053); no backlog item ready -> refill pass (protocol step 4). Angles: lunar / geomagnetic effects; dividend season; Fibonacci / topological methods; opening-range breakout; log-periodic bubbles. Result: sources logged, no item added. Why: no source opened gives a fixed, signed, lagged EUR/USD rule with evidence net of costs. This falls short of the protocol's "add 2-3 items"; padding the queue was judged worse. 0 trials. The R601 PIPELINE BLOCKED notice and the R775 B12 data-source question still await a human decision; not resent. A durable data copy is still needed before 2027-02-05. Clone was on detached HEAD; checked out main. add_repo was not available in this session; the existing clone was used. pytest 481 passed.
- 2026-12-18 R838: Actions idle (last run 50150494725, recorded as E053); no backlog item ready -> refill pass (protocol step 4). Angles: copula pairs trading; terror attacks / earthquakes; jumps and cojumps; retail herding. Result: sources logged, no item added. Why: no source opened gives a fixed, signed, lagged EUR/USD rule with evidence net of costs. This falls short of the protocol's "add 2-3 items"; padding the queue was judged worse. 0 trials. The R601 PIPELINE BLOCKED notice and the R775 B12 data-source question still await a human decision; not resent. A durable data copy is still needed before 2027-02-05. Clone was on detached HEAD; checked out main. add_repo was not available in this session; the existing clone was used. pytest 481 passed.
- 2026-12-18 R839: Actions idle (last run 50150494725, recorded as E053); no backlog item ready -> refill pass (protocol step 4). Angles: nearest-neighbour / shape matching; tick size and price clustering; same-time-of-day periodicity; COVID / mobility data. Result: sources logged, no item added. Why: no source opened gives an untested, fixed, signed, lagged EUR/USD rule with evidence net of costs. This falls short of the protocol's "add 2-3 items"; padding the queue was judged worse. 0 trials. The R601 PIPELINE BLOCKED notice and the R775 B12 data-source question still await a human decision; not resent. A durable data copy is still needed before 2027-02-05. Clone was on detached HEAD; checked out main. add_repo was not available in this session; the existing clone was used. pytest 481 passed.
- 2026-12-19 R840: Actions idle (last run 50150494725, recorded as E053); no backlog item ready -> refill pass (protocol step 4). Angles: high-low range / volatility state; lagged commodity index returns; GARCH-in-mean risk premium; stock-market circuit breakers. Result: sources logged, no item added. Why: no source opened gives an untested, fixed, signed, lagged EUR/USD rule with evidence net of costs. This falls short of the protocol's "add 2-3 items"; padding the queue was judged worse. 0 trials. The R601 PIPELINE BLOCKED notice and the R775 B12 data-source question still await a human decision; not resent. A durable data copy is still needed before 2027-02-05. Clone was on detached HEAD; checked out main. add_repo was not available in this session; the existing clone was used. pytest 481 passed.
- 2026-12-19 R841: Actions idle (last run 50150494725, recorded as E053); no backlog item ready -> refill pass (protocol step 4). Angles: US shutdowns / debt ceiling; order-flow toxicity; wavelet / drawdown-reversal rules; foreign official Treasury holdings. Result: sources logged, no item added. Why: no source opened gives an untested, fixed, signed, lagged EUR/USD rule with evidence net of costs. This falls short of the protocol's "add 2-3 items"; padding the queue was judged worse. 0 trials. The R601 PIPELINE BLOCKED notice and the R775 B12 data-source question still await a human decision; not resent. A durable data copy is still needed before 2027-02-05. Clone was on detached HEAD; checked out main. add_repo was not available in this session; the existing clone was used. pytest 481 passed.
- 2026-12-19 R842: Actions idle (last run 50150494725, recorded as E053); no backlog item ready -> refill pass (protocol step 4). Angles: diffusion / generative forecasting; relative central bank balance sheets; investor inattention; spread widening. Result: sources logged, no item added. Why: no source opened gives an untested, fixed, signed, lagged EUR/USD rule with evidence net of costs. This falls short of the protocol's "add 2-3 items"; padding the queue was judged worse. 0 trials. The R601 PIPELINE BLOCKED notice and the R775 B12 data-source question still await a human decision; not resent. A durable data copy is still needed before 2027-02-05. Clone was on detached HEAD; checked out main. add_repo was not available in this session; the existing clone was used. pytest 481 passed.
- 2026-12-19 R843: Actions idle (last run 50150494725, recorded as E053); no backlog item ready -> refill pass (protocol step 4). Angles: currency factor momentum; relative Nelson-Siegel yield-curve factors; global imbalances; customer-segment order flow. Result: sources logged, no item added. Why: the one signed, lagged rule found (relative curvature) is monthly and pooled, with too few dev months to test; the rest have no EUR/USD rule or need data we do not hold. This falls short of the protocol's "add 2-3 items"; padding the queue was judged worse. 0 trials. The R601 PIPELINE BLOCKED notice and the R775 B12 data-source question still await a human decision; not resent. A durable data copy is still needed before 2027-02-05. Clone was on detached HEAD; checked out main. add_repo was not available in this session; the existing clone was used. pytest 481 passed.
- 2026-12-19 R844: Actions idle (last run 50150494725, recorded as E053); no backlog item ready -> refill pass (protocol step 4). Angles: reserve / sovereign wealth fund rebalancing; stock and bond market signals; geopolitical / disaster risk; cross-border M&A. Result: sources logged, no item added. Why: the one signed, lagged rule found (net M&A inflows) is monthly and multi-currency and needs deal data we do not hold; the rest have no EUR/USD rule. This falls short of the protocol's "add 2-3 items"; padding the queue was judged worse. 0 trials. The R601 PIPELINE BLOCKED notice and the R775 B12 data-source question still await a human decision; not resent. A durable data copy is still needed before 2027-02-05. Clone was on detached HEAD; checked out main. add_repo was not available in this session; the existing clone was used. pytest 481 passed.
- 2026-12-19 R845: Actions idle (last run 50150494725, recorded as E053); no backlog item ready -> refill pass (protocol step 4). Angles: air pollution / sleep / heat; head-and-shoulders and support/resistance; government bond supply; FX futures open interest / volume. Result: sources logged, no item added. Why: the one lagged effect found (low-volume reversal) is pooled and its family was already tested (E033); the rest have no EUR/USD rule or do not cover costs. This falls short of the protocol's "add 2-3 items"; padding the queue was judged worse. 0 trials. The R601 PIPELINE BLOCKED notice and the R775 B12 data-source question still await a human decision; not resent. A durable data copy is still needed before 2027-02-05. Clone was on detached HEAD; checked out main. add_repo was not available in this session; the existing clone was used. pytest 481 passed.
- 2026-12-19 R846: Actions idle (last run 50150494725, recorded as E053); no backlog item ready -> refill pass (protocol step 4). Angles: recent intraday rules with costs; stablecoin flows; round-number stops; profit repatriation; dealer leverage ratio; hedge fund flow; high-frequency traders. Result: sources logged, no item added. Why: the one signed intraday effect found (round-number crossing) was already tested both ways (E018, E045, NONE); the rest have no EUR/USD rule in the parts read, or need data we do not hold. One paper (Du-Strasser-Verdelhan 2025) could not be opened (redirect, fetch permission timeout) and is left open. This falls short of the protocol's "add 2-3 items"; padding the queue was judged worse. 0 trials. The R601 PIPELINE BLOCKED notice and the R775 B12 data-source question still await a human decision; not resent. A durable data copy is still needed before 2027-02-05. Clone was on detached HEAD; checked out main. add_repo was not available in this session; the existing clone was used. pytest 481 passed.
- 2026-12-19 R847: Actions idle (last run 50150494725, recorded as E053); no backlog item ready -> refill pass (protocol step 4). Angles: dealer balance sheets (retry); same-time-of-day intraday predictability; macro attention; digital euro announcements. Result: sources logged, no item added. Why: no source opened gives a new signed, lagged EUR/USD rule; two papers could not be opened and are left open. This falls short of the protocol's "add 2-3 items"; padding the queue was judged worse. 0 trials. The R601 PIPELINE BLOCKED notice and the R775 B12 data-source question still await a human decision; not resent. A durable data copy is still needed before 2027-02-05. Clone was on detached HEAD; checked out main. add_repo was not available in this session; the existing clone was used. pytest 481 passed.
- 2026-12-19 R848: Actions idle (last run 50150494725, recorded as E053); no backlog item ready -> refill pass (protocol step 4). Angles: pockets of predictability; passive limit-order execution; path-dependent volatility / path signatures; structural-break rules. Result: sources logged, no item added. Why: no source opened gives a new signed, lagged EUR/USD rule with costs. This falls short of the protocol's "add 2-3 items"; padding the queue was judged worse. 0 trials. The R601 PIPELINE BLOCKED notice and the R775 B12 data-source question still await a human decision; not resent. A durable data copy is still needed before 2027-02-05. Clone was on detached HEAD; checked out main. add_repo was not available in this session; the existing clone was used. pytest 481 passed.
- 2026-12-19 R849: Actions idle (last run 50150494725, recorded as E053); no backlog item ready -> refill pass (protocol step 4). Angles: 2015 London fix reform / post-fix reversal; lagged oil; Treasury convenience yield; recent intraday EUR/USD work. Result: sources logged, no item added. Why: the closest candidate (month-end post-fix fade, Ito-Yamada 2017) is EUR-specific and signed, but has 72 dev events, a published effect near 1 bp and a published sample inside dev, so a test could not detect it; judged a wasted trial. This falls short of the protocol's "add 2-3 items"; padding the queue was judged worse. 0 trials. The R601 PIPELINE BLOCKED notice and the R775 B12 data-source question still await a human decision; not resent. A durable data copy is still needed before 2027-02-05. Clone was on detached HEAD; checked out main. add_repo was not available in this session; the existing clone was used. pytest 481 passed.
- 2026-12-19 R850: Actions idle (last run 50150494725, recorded as E053); no backlog item ready -> refill pass (protocol step 4). Angles: quantum machine learning; triple-barrier / meta-labeling (unread part of the R477 source); tail index; earnings season; semivariance. Result: sources logged, no item added. Why: the one costed EUR/USD intraday result (arXiv 2404.01866) needs commodity data we do not hold and settings we could not find; a price-only substitute would be our own invention, not a replication. This falls short of the protocol's "add 2-3 items"; padding the queue was judged worse. 0 trials. The R601 PIPELINE BLOCKED notice and the R775 B12 data-source question still await a human decision; not resent. A durable data copy is still needed before 2027-02-05. Clone was on detached HEAD; checked out main. add_repo was not available in this session; the existing clone was used. pytest 481 passed.
- 2026-12-19 R851: Actions idle (last run 50150494725, recorded as E053); no backlog item ready -> refill pass (protocol step 4). Angles: sovereign credit ratings; Wasserstein regime clustering; fund flows; limit order book imbalance. Result: one new source logged, five already logged, no item added. Why: no source opened gives a new signed, lagged EUR/USD rule testable on data we hold. This falls short of the protocol's "add 2-3 items"; padding the queue was judged worse. 0 trials. The R601 PIPELINE BLOCKED notice and the R775 B12 data-source question still await a human decision; not resent. A durable data copy is still needed before 2027-02-05. Clone was on detached HEAD; checked out main. add_repo was not available in this session; the existing clone was used. pytest 481 passed.
- 2026-12-19 R852: Actions idle (last run 50150494725, recorded as E053); no backlog item ready -> refill pass (protocol step 4). Angles: bid-ask bounce; TWAP / clock-time execution; currency option volume; natural disasters. Result: four new sources logged, two already logged, no item added. Why: no source opened gives a new signed, lagged EUR/USD rule testable on data we hold. This falls short of the protocol's "add 2-3 items"; padding the queue was judged worse. 0 trials. The R601 PIPELINE BLOCKED notice and the R775 B12 data-source question still await a human decision; not resent. A durable data copy is still needed before 2027-02-05. Clone was on detached HEAD; checked out main. add_repo was not available in this session; the existing clone was used. pytest 481 passed.
- 2026-12-19 R853: Actions idle (last run 50150494725, recorded as E053); no backlog item ready -> refill pass (protocol step 4). Angles: same-time-of-day periodicity; CME margin changes; option gamma hedging; LLM news sentiment. Result: four new sources logged, one already logged, no item added. Why: no source opened gives a new signed, lagged EUR/USD rule testable on data we hold. This falls short of the protocol's "add 2-3 items"; padding the queue was judged worse. 0 trials. The R601 PIPELINE BLOCKED notice and the R775 B12 data-source question still await a human decision; not resent. A durable data copy is still needed before 2027-02-05. Clone was on detached HEAD; checked out main. add_repo was not available in this session; the existing clone was used. pytest first gave 3 failed / 478 passed because statsmodels was not installed in the container; after pip install -e ".[dev]", 481 passed.
- 2026-12-19 R854: Actions idle (last run 50150494725, recorded as E053); no backlog item ready -> refill pass (protocol step 4). Angles: time-series foundation models; StockTwits / tweet sentiment; copula rules; MAX / lottery effect. Result: five new sources logged, three already logged, no item added. Why: no source opened gives a new signed, lagged EUR/USD rule testable on data we hold. This falls short of the protocol's "add 2-3 items"; padding the queue was judged worse. 0 trials. The R601 PIPELINE BLOCKED notice and the R775 B12 data-source question still await a human decision; not resent. A durable data copy is still needed before 2027-02-05. Clone was on detached HEAD; checked out main. add_repo was not available in this session; the existing clone was used. pytest 481 passed.
- 2026-12-19 R855: Actions idle (last run 50150494725, recorded as E053); no backlog item ready -> refill pass (protocol step 4). Angles: association rules; nearest-neighbour matching; mutual information; Hurst / multifractal rules. Result: B67 (FRAMA, N = 131) added as `ready`, with B67v for val. Why: the rule is published, signed, lagged and fully specified apart from the odd-N split, the claimed size (about 10 pips/day) is far above the detection limit, and the dev test dates all fall after the paper's sample. Prior is low: in-sample N, no costs, no significance. A synthetic check tested whether same-day look-ahead explains the published return; it gives about 66%/yr against 24.5% published, so the question stays open and was not used to reject or support the item. One experiment item plus its val confirmation, short of two independent ideas; padding judged worse. Not pre-registered in this run (one step per run). 0 trials. The R601 notice and the R775 B12 question still await a human decision; not resent. add_repo was not available in this session; the existing clone was used (detached HEAD, checked out main). pytest 481 passed (run before the standalone synthetic script was added; no package code changed).
- 2026-12-19 R856: Actions idle (last run 50150494725, recorded as E053); top `ready` item B67 -> pre-registered as E054 (protocol step 3). Why: only ready item; published, signed, lagged daily rule on existing bars. Rule and parameters unchanged from the R855 draft; details fixed before data: at alpha = 1 the previous signal is kept (F = C exactly), zero range gives Dim = 1, first-date high/low window, E050 exclusion order. Queued on research-batch, dev only. 0 trials until it runs. The R601 notice and the R775 B12 question still await a human decision; not resent. Clone was on detached HEAD; checked out main; add_repo was not available in this session. pytest 489 passed.
- 2026-12-19 R857: run 50511687954 (E054) completed; outputs (commit b1cdc1b) were unrecorded -> collect (protocol priority 1). Applied the pre-registered B67 rule exactly: mean -0.568 pips/day is not positive -> NONE. B67 `done`; B67v closed unearned, 0 trials (only SIGNAL earns val). Not a lead. Trials dev 264, val 9, total 273. Headline figures recomputed from E054_daily.csv and match. The R601 notice and the R775 B12 question still await a human decision; not resent. A durable data copy is still needed before 2027-02-05. Clone was on detached HEAD; checked out main; add_repo was not available in this session. pytest 489 passed.
- 2026-12-19 R858: Actions idle (last run 50511687954, recorded as E054); no backlog item ready -> refill pass (protocol step 4). Angles: genetic programming; dynamic mode decomposition / optimal stopping; SETAR / STAR; opening-range breakouts; envelope and stochastic rules; visibility graph / entropy; echo state networks. Result: three new sources logged, six already logged, no item added. Why: no source opened gives a new signed, lagged EUR/USD rule testable on data we hold. This falls short of the protocol's "add 2-3 items"; padding the queue was judged worse. 0 trials. The R601 PIPELINE BLOCKED notice and the R775 B12 data-source question still await a human decision; not resent. A durable data copy is still needed before 2027-02-05. Clone was on detached HEAD; checked out main. add_repo was not available in this session; the existing clone was used. pytest 489 passed.
- 2026-12-19 R859: Actions idle (last run 50511687954, recorded as E054); no backlog item ready -> refill pass (protocol step 4). Angles: fuzzy logic / particle swarm; harmonic patterns; volume spread analysis; air pollution; PPP deviation; trading-range break-out; SDR / reserve rebalancing. Result: one new source logged, the other opened sources were already logged, no item added. Why: no source opened gives a new signed, lagged EUR/USD rule testable on data we hold. This falls short of the protocol's "add 2-3 items"; padding the queue was judged worse. 0 trials. The R601 PIPELINE BLOCKED notice and the R775 B12 data-source question still await a human decision; not resent. A durable data copy is still needed before 2027-02-05. Clone was on detached HEAD with a stale local main (50 commits behind, nothing unpushed); main reset to origin/main. add_repo was not available in this session; the existing clone was used. pytest 489 passed.
- 2026-12-19 R860: Actions idle (last run 50511687954, recorded as E054); no backlog item ready -> refill pass (protocol step 4). Angles: option-expiry pinning; grid trading; log-periodic power law; point-and-figure; path signatures / diffusion models; streaks and runs (chosen for few earlier mentions). Result: six new sources logged, no item added. Why: no source opened gives a fixed, signed, lagged EUR/USD rule testable on data we hold. This falls short of the protocol's "add 2-3 items"; padding the queue was judged worse. 0 trials. The R601 PIPELINE BLOCKED notice and the R775 B12 data-source question still await a human decision; not resent. A durable data copy is still needed before 2027-02-05. Clone was on detached HEAD; checked out main. add_repo was not available in this session; the existing clone was used. pytest 489 passed.
- 2026-12-19 R861: Actions idle (last run 50511687954, recorded as E054); no backlog item ready -> refill pass (protocol step 4). Angles: information discreteness; kernel / local polynomial rules; commodity channel index; M&A flows; hidden Markov intraday models; Hilbert / zigzag / range rules (chosen for few earlier mentions). Result: seven new sources logged, no item added. Why: no source opened gives a fixed, signed, lagged EUR/USD rule with a credible prior outside families already closed. This falls short of the protocol's "add 2-3 items"; padding the queue was judged worse. 0 trials. The R601 PIPELINE BLOCKED notice and the R775 B12 data-source question still await a human decision; not resent. A durable data copy is still needed before 2027-02-05. add_repo was not available in this session; the existing clone was used. pytest 489 passed.
- 2026-12-19 R862: Actions idle (last run 50511687954, recorded as E054); no backlog item ready -> refill pass (protocol step 4). Angles: average directional index; automated trendlines; Bayesian / dynamic model averaging; trade policy uncertainty; symbolic dynamics / relative vigor / variance ratio (chosen for few earlier mentions). Result: three new sources logged, no item added. Why: no source opened gives a fixed, signed, lagged EUR/USD rule testable with adequate power on data we hold. This falls short of the protocol's "add 2-3 items"; padding the queue was judged worse. 0 trials. The R601 PIPELINE BLOCKED notice and the R775 B12 data-source question still await a human decision; not resent. A durable data copy is still needed before 2027-02-05. Clone was on detached HEAD; checked out main. add_repo was not available in this session; the existing clone was used. pytest 489 passed.
- 2026-12-19 R863: Actions idle (last run 50511687954, recorded as E054); no backlog item ready -> refill pass (protocol step 4). Angles: reinforcement-learning policies; Market Profile value area; corporate / customer order flow; swaption-implied skew; aggregate earnings news (chosen for few earlier mentions). Result: new sources logged, no item added. Why: no source opened gives a fixed, signed, lagged EUR/USD rule testable on data we hold. This falls short of the protocol's "add 2-3 items"; padding the queue was judged worse. 0 trials. The R601 PIPELINE BLOCKED notice and the R775 B12 data-source question still await a human decision; not resent. A durable data copy is still needed before 2027-02-05. Clone was on detached HEAD; checked out main. add_repo was not available in this session; the existing clone was used. pytest 489 passed.
- 2026-12-20 R864: Actions idle (last run 50511687954, recorded as E054); no backlog item ready -> refill pass (protocol step 4). Angles: on-balance / tick volume; gradient boosting; chaos / Lyapunov prediction; futures trading halts; cash-flow hedging with time-varying beta (chosen for few earlier mentions). Result: eight new sources logged, no item added. Why: no source opened gives a fixed, signed, lagged EUR/USD rule testable on data we hold. This falls short of the protocol's "add 2-3 items"; padding the queue was judged worse. 0 trials. The R601 PIPELINE BLOCKED notice and the R775 B12 data-source question still await a human decision; not resent. A durable data copy is still needed before 2027-02-05. Clone was on detached HEAD; checked out main. add_repo was not available in this session; the existing clone was used. pytest 489 passed.
- 2026-12-20 R865: Actions idle (last run 50511687954, recorded as E054); no backlog item ready -> refill pass (protocol step 4). Angles: extreme value / tail index; matrix profile and dynamic time warping; Treasury bill supply; survey and dealer disagreement; volume profile / order book imbalance (chosen for few earlier mentions). Result: seven new sources or versions logged, one re-opened, no item added. Why: no source opened gives a fixed, signed, lagged EUR/USD rule outside families already closed. This falls short of the protocol's "add 2-3 items"; padding the queue was judged worse. 0 trials. The R601 PIPELINE BLOCKED notice and the R775 B12 data-source question still await a human decision; not resent. A durable data copy is still needed before 2027-02-05. add_repo was not available in this session; the existing clone was used. pytest 489 passed.
- 2026-12-20 R866: Actions idle (last run 50511687954, recorded as E054); no backlog item ready -> refill pass (protocol step 4). Angles: support vector machines; barrier options / structured products; singular spectrum / empirical mode decomposition; quantile / expectile regression; margin calls / central clearing (chosen for few earlier mentions). Result: seven sources or versions logged, no item added. Why: no source opened gives a fixed, signed, lagged EUR/USD rule testable on data we hold. This falls short of the protocol's "add 2-3 items"; padding the queue was judged worse. 0 trials. The R601 PIPELINE BLOCKED notice and the R775 B12 data-source question still await a human decision; not resent. A durable data copy is still needed before 2027-02-05. Clone was on detached HEAD; checked out main. add_repo was not available in this session; the existing clone was used. pytest 489 passed.
- 2026-12-20 R867: Actions idle (last run 50511687954, recorded as E054); no backlog item ready -> refill pass (protocol step 4). Angles: genetic / symbolic regression, graph neural networks, realized semivariance / signed jumps, natural disasters, language-model sentiment (chosen for few earlier mentions). Result: five new sources logged, one re-opened, no item added. Why: no source opened gives a fixed, signed, lagged EUR/USD rule testable on data we hold. This falls short of the protocol's "add 2-3 items"; padding the queue was judged worse. 0 trials. The R601 PIPELINE BLOCKED notice and the R775 B12 data-source question still await a human decision; not resent. The 2027-02-05 data-artifact expiry was only in the logs, so it was added to agent_logs/LEADS.md. Clone was on detached HEAD; checked out main. add_repo was not available in this session; the existing clone was used. pytest 489 passed.
- 2026-12-20 R868: Actions idle (last run 50511687954, recorded as E054); no backlog item ready -> refill pass (protocol step 4). Angles: cross-currency basis; Turtle breakout; VIX futures / option-implied term structure; overnight gap reversal; Benford / digit clustering (mostly chosen for few earlier mentions). Result: seven new sources logged, no item added. Why: no source opened gives a fixed, signed, lagged EUR/USD rule testable on data we hold. This falls short of the protocol's "add 2-3 items"; padding the queue was judged worse. 0 trials. The R601 PIPELINE BLOCKED notice and the R775 B12 data-source question still await a human decision; not resent. A durable data copy is still needed before 2027-02-05. Clone was on detached HEAD; checked out main. add_repo was not available in this session; the existing clone was used. pytest 489 passed.
- 2026-12-20 R869: Actions idle (last run 50511687954, recorded as E054); no backlog item ready -> refill pass (protocol step 4). Angles: head-and-shoulders; nearest neighbour; point-and-figure; terror attacks; RSI / stochastic oscillator (chosen for low term counts, but all had been covered before, so overlap was high). Result: four new sources logged, five re-opened or duplicate copies, no item added. Why: no source opened gives a fixed, signed, lagged EUR/USD rule that plausibly survives costs on data we hold. This falls short of the protocol's "add 2-3 items"; padding the queue was judged worse. 0 trials. The R601 PIPELINE BLOCKED notice and the R775 B12 data-source question still await a human decision; not resent. A durable data copy is still needed before 2027-02-05. Clone was on detached HEAD; checked out main. add_repo was not available in this session; the existing clone was used. pytest 489 passed.
- 2026-12-20 R870: Actions idle (last run 50511687954, recorded as E054); no backlog item ready -> refill pass (protocol step 4). Angles: sovereign CDS; opening-range / previous-day breakout; bank stock returns; heat waves / meteor showers; repo and funding stress (mostly chosen for few earlier mentions). Result: seven new sources logged, no item added. Why: no source opened gives a fixed, signed, lagged EUR/USD rule testable on data we hold. This falls short of the protocol's "add 2-3 items"; padding the queue was judged worse. 0 trials. The R601 PIPELINE BLOCKED notice and the R775 B12 data-source question still await a human decision; not resent. A durable data copy is still needed before 2027-02-05. Clone was on detached HEAD; checked out main. add_repo was not available in this session; the existing clone was used. pytest 489 passed.
- 2026-12-23 R871: Actions idle (last run 50511687954, recorded as E054); no backlog item ready -> refill pass (protocol step 4). Angles: ZEW release; Jackson Hole symposium; ECB blackout period (chosen for zero or few entries in academic_studies.md). Result: one new source logged, one re-opened, no item added. Why: no source opened gives a fixed, signed, lagged EUR/USD rule with a significance test and enough dev events. This falls short of the protocol's "add 2-3 items"; padding the queue was judged worse. 0 trials. The R601 PIPELINE BLOCKED notice and the R775 B12 data-source question still await a human decision; not resent. A durable data copy is still needed before 2027-02-05. Clone was on detached HEAD; checked out main. add_repo was not available in this session; the existing clone was used. pytest 489 passed.
- 2026-12-23 R872: Actions idle (last run 50511687954, recorded as E054); no backlog item ready -> refill pass (protocol step 4). Angles: FX option expiry pinning; triple witching; Christmas / year-end holiday (zero or few entries in academic_studies.md). Result: one new source logged, no item added. Why: no source gives a fixed, signed, lagged EUR/USD rule with a test and enough dev events; padding the queue would break the admission rule. PIPELINE BLOCKED notice (R601) not resent.
- 2026-12-23 R873: Actions idle (last run 50511687954, recorded as E054); no backlog item ready -> refill pass (protocol step 4). Angles: ECB accounts / communication; US Treasury auctions; German state CPI (narrow event angles not yet searched in this form). Result: two new sources logged, no item added. Why: no source gives a fixed, signed, lagged EUR/USD rule with a test; padding the backlog with unsupported items would only inflate the trial count.
- 2026-12-23 R874: Actions idle (last run 50511687954, recorded as E054); no backlog item ready -> refill pass (protocol step 4). Angles: Michigan sentiment release; durable goods / housing starts; European Council / Eurogroup days (zero or few entries in academic_studies.md). Result: one new source logged, no item added. Why: no source gives a fixed, signed, lagged EUR/USD rule with a test; padding the backlog would only inflate the trial count. PIPELINE BLOCKED notice (R601) not resent. Clone was on detached HEAD; checked out main. pytest 489 passed.
- 2026-12-23 R875: Actions idle (last run 50511687954, recorded as E054); no backlog item ready -> refill pass (protocol step 4). Angles: US jobless claims; US retail sales; German Ifo (event angles not yet searched in this form). Result: no new source, no item added. Why: only release news pages, no signed lagged EUR/USD rule with a test; padding the backlog would only inflate the trial count. PIPELINE BLOCKED notice (R601) not resent. Clone was on detached HEAD; checked out main. pytest 489 passed.
- 2026-12-23 R876: Actions idle (last run 50511687954, recorded as E054); no backlog item ready -> refill pass (protocol step 4). Angles: US JOLTS; US PCE; euro area GDP flash (no entries in academic_studies.md). Result: no new source, no item added. Why: only release news pages, no signed lagged EUR/USD rule with a test; padding the backlog would only inflate the trial count. PIPELINE BLOCKED notice (R601) not resent. Clone was on detached HEAD; checked out main. pytest 489 passed.
- 2026-12-23 R877: Actions idle (last run 50511687954, recorded as E054); no backlog item ready -> refill pass (protocol step 4). Angles: German Bund auctions; order flow imbalance; sentix release (no or few entries in academic_studies.md). Result: one new source logged, no item added. Why: no source gives a fixed, signed, lagged EUR/USD rule with a test, and OFI needs order-book data we do not hold; padding the backlog would only inflate the trial count. PIPELINE BLOCKED notice (R601) not resent. Clone was on detached HEAD; checked out main. pytest 489 passed.
- 2026-12-23 R878: Actions idle (last run 50511687954, recorded as E054); no backlog item ready -> refill pass (protocol step 4). Angles: Philadelphia Fed survey; PBOC USD/CNY fixing; euro area balance of payments release (no or few entries in academic_studies.md). Result: no new source, no item added. Why: only calendar, news and press-release pages, no signed lagged EUR/USD rule with a test; padding the backlog would only inflate the trial count. PIPELINE BLOCKED notice (R601) not resent. Clone was on detached HEAD; checked out main. pytest 489 passed.
- 2026-12-23 R879: Actions idle (last run 50511687954, recorded as E054); no backlog item ready -> refill pass (protocol step 4). Angles: ISM manufacturing release; Halloween / sell-in-May; turn-of-the-month (zero or few entries in academic_studies.md). Result: one commentary page logged, no item added. Why: no source gives a fixed, signed, lagged EUR/USD rule with a test and enough dev events; padding the backlog would only inflate the trial count. PIPELINE BLOCKED notice (R601) not resent. Clone was on detached HEAD; checked out main. pytest 489 passed.
- 2026-12-23 R880: Actions idle (last run 50511687954, recorded as E054); no backlog item ready -> refill pass (protocol step 4). Angles: German industrial production release; US productivity / unit labor costs; euro area M3 (no or few entries in academic_studies.md). Result: one new study logged (FRBNY SR 626, contemporaneous only), no item added. Why: no source gives a fixed, signed, lagged EUR/USD rule with a test and enough dev events; padding the backlog would only inflate the trial count. PIPELINE BLOCKED notice (R601) not resent. Clone was on detached HEAD; checked out main.
- 2026-12-23 R881: Actions idle (last run 50511687954, recorded as E054); no backlog item ready -> refill pass (protocol step 4). Angles: Conference Board LEI release; Japanese fiscal year-end repatriation; Eurogroup meetings (zero or few entries in research/). Result: one new source logged (OeNB MoP Q1/05, contemporaneous only), no item added. Why: no source gives a fixed, signed, lagged EUR/USD rule with a test and enough dev events; padding the backlog would only inflate the trial count. PIPELINE BLOCKED notice (R601) not resent. Clone was on detached HEAD; checked out main. pytest 489 passed.
- 2026-12-23 R882: Actions idle (last run 50511687954, recorded as E054); no backlog item ready -> refill pass (protocol step 4). Angles: Chicago PMI release; US Treasury quarterly refunding; "dollar smile" risk-on/risk-off (few entries in research/). Result: two new sources logged (Somogyi-Wallen-Xu 2025 Treasury auctions, bond yields only; Della Corte-Gao-Jeanneret 2022 expected currency returns, in-sample monthly panel), no item added. Why: no source gives a fixed, signed, lagged EUR/USD rule with a test and enough dev events; padding the backlog would only inflate the trial count. PIPELINE BLOCKED notice (R601) not resent. Clone was on detached HEAD; checked out main. pytest 489 passed.
- 2026-12-23 R883: Actions idle (last run 50511687954, recorded as E054); no backlog item ready -> refill pass (protocol step 4). Angles: Bank of Japan policy decisions; ECB TLTRO announcements; Swiss National Bank / foreign UMP spillovers (few entries in research/). Result: two new sources logged (ECB WP 2982 TLTROIII event study, bond yields only; SNB WP 2016-09 UMP spillovers to CHF, abstract only), no item added. Why: no source gives a fixed, signed, lagged EUR/USD rule with a test and enough dev events; padding the backlog would only inflate the trial count. PIPELINE BLOCKED notice (R601) not resent. Clone was on detached HEAD; checked out main. pytest 489 passed.
- 2026-12-23 R884: Actions idle (last run 50511687954, recorded as E054); no backlog item ready -> refill pass (protocol step 4). Angles: euro area flash PMI release; Fed officials' speeches; Asian holiday (Golden Week / Lunar New Year) liquidity (few entries in research/). Result: one new source logged (Mazidi 2021 UZH thesis, contemporaneous tone regressions only), no item added. Why: no source gives a fixed, signed, lagged EUR/USD rule with a test and enough dev events; padding the backlog would only inflate the trial count. PIPELINE BLOCKED notice (R601) not resent. Clone was on detached HEAD; checked out main. pytest 489 passed.
- 2026-12-23 R885: Actions idle (last run 50511687954, recorded as E054); no backlog item ready -> refill pass (protocol step 4). Angles: Kalman-filter trend; Ichimoku rule; single-pair daily time-series momentum (zero or few entries in research/). Result: three new sources logged (Dagenais 2020, Melvin-Pan-Wikstrom 2020, Baltas-Kosowski 2015), none a fixed, signed, lagged EUR/USD rule with holdout and costs that is not already tested; no item added. 0 trials used.
- 2026-12-23 R886: Actions idle (last run 50511687954, recorded as E054); no backlog item ready -> refill pass (protocol step 4). Angles: Empire State manufacturing survey release; NFIB small business optimism release; EIA weekly crude inventory release (zero or few entries in research/). Result: one new source logged (Bartolini-Goldberg-Sacarny 2008, contemporaneous surprise responses only), no item added. Why: no source gives a fixed, signed, lagged EUR/USD rule with a test and enough dev events; padding the backlog would only inflate the trial count. PIPELINE BLOCKED notice (R601) not resent. Clone was on detached HEAD; checked out main. pytest 489 passed.
- 2026-12-23 R887: Actions idle (last run 50511687954, recorded as E054); no backlog item ready -> refill pass (protocol step 4). Angles: US existing home sales release; Bank of England MPC spillover; Fed dollar swap lines (few entries in research/). Result: three sources logged (FXStreet 2018 commentary, CESifo WP 2613 abstract, NBER w31901), none a fixed, signed, lagged EUR/USD rule with a test and enough dev events; no item added. 0 trials used. PIPELINE BLOCKED notice (R601) not resent. Clone was on detached HEAD; checked out main. pytest 489 passed.
- 2026-12-23 R888: Actions idle (last run 50511687954, recorded as E054); no backlog item ready -> refill pass (protocol step 4). Angles: London lunchtime reversal; volatility-managed single-pair FX trend; December seasonality. Result: one new source logged (NBER w32900, multi-currency portfolio), no item added. Why: no source gives a fixed, signed, lagged EUR/USD rule with a test and enough dev events; padding the backlog would only inflate the trial count. 0 trials used. PIPELINE BLOCKED notice (R601) not resent. Clone was on detached HEAD; checked out main. pytest 489 passed.
- 2026-12-24 R889: Actions idle (last run 50511687954, recorded as E054); no backlog item ready -> refill pass (protocol step 4). Angles: China PMI release; ECB President speeches; USD/JPY Tokyo -> EUR/USD lead-lag (few entries in research/). Result: one new source logged (Ito & Hashimoto NBER-EASE 17, EBS order flow, in-sample, <30 min), no item added. Why: no source gives a fixed, signed, lagged EUR/USD rule with a test and enough dev events; padding the backlog would only inflate the trial count. 0 trials used. PIPELINE BLOCKED notice (R601) not resent. Clone was on detached HEAD; checked out main. pytest 489 passed.
- 2026-12-24 R890: Actions idle (last run 50511687954, recorded as E054); no backlog item ready -> refill pass (protocol step 4). Angles: Japanese toshin launches; US April tax day USD demand; Tokyo-close -> pre-London reversal (0-few entries in research/). Result: one new source logged (Kamio, Daiwa IR column 2017, qualitative, no FX test), no item added. Why: no source gives a fixed, signed, lagged EUR/USD rule with a test and enough dev events; padding the backlog would only inflate the trial count. 0 trials used. PIPELINE BLOCKED notice (R601) not resent. Clone was on detached HEAD; checked out main and pulled.
- 2026-12-24 R891: Actions idle (last run 50511687954, recorded as E054); no backlog item ready -> refill pass (protocol step 4). Angles: US advance GDP release; ISM services PMI; factory orders / consumer credit (0-4 entries in research/backlog.md). Result: one new source logged (Dey & Neely 2010 survey, contemporaneous only), no item added. Why: no source gives a fixed, signed, lagged EUR/USD rule with a test; surprise-signed rules need consensus data not held. 0 trials used. PIPELINE BLOCKED notice (R601) not resent.
- 2026-12-24 R892: Actions idle (last run 50511687954, recorded as E054); no backlog item ready -> refill pass (protocol step 4). Angles: German unemployment release; euro area unemployment / retail sales; US Treasury FX report (0-10 entries in research/backlog.md). Result: no new verified source (CEQURA WP 8 not opened, UNVERIFIED), no item added. Why: no source gives a fixed, signed, lagged EUR/USD rule with a test; surprise-signed rules need consensus data not held. 0 trials used. PIPELINE BLOCKED notice (R601) not resent. Clone was on detached HEAD; checked out main and pulled. pytest 489 passed.
- 2026-12-24 R893: Actions idle (last run 50511687954, recorded as E054); no backlog item ready -> refill pass (protocol step 4). Angles: Bank of Canada decision spillover; US CPI post-release drift; euro area HICP flash. Result: two new sources logged (Aublin & Camara arXiv 2509.13578; LSEG CPI tick note), both contemporaneous / no EUR/USD, no item added. Why: no source gives a fixed, signed, lagged EUR/USD rule with a test; (b) and (c) angles already closed earlier. 0 trials used. PIPELINE BLOCKED notice (R601) not resent. pytest 489 passed.
- 2026-12-24 R894: Actions idle (last run 50511687954, recorded as E054); no backlog item ready -> refill pass (protocol step 4). Angles: US TIC release; Fed Chair semiannual testimony; ECB Financial Stability Review. Result: one new source logged (Alexopoulos et al. U Toronto WP 737), no FX coverage, no item added. Why: no source gives a fixed, signed, lagged EUR/USD rule with a test. 0 trials used. PIPELINE BLOCKED notice (R601) not resent. Clone was on detached HEAD; checked out main and pulled. pytest 489 passed.
- 2026-12-24 R895: Actions idle (last run 50511687954, recorded as E054); no backlog item ready -> refill pass (protocol step 4). Angles: Conference Board consumer confidence; US housing starts / building permits; European Council summit outcomes. Result: two new sources logged (FRB IFDP 973; ECB IRE June 2026 Focus box), no item added. Why: no source gives a fixed, signed, lagged EUR/USD rule with a test on data we hold. 0 trials used.
- 2026-12-24 R896: Actions idle (last run 50511687954, recorded as E054); no backlog item ready -> refill pass (protocol step 4). Angles: McGinley Dynamic; MESA adaptive MA (MAMA/FAMA); Chande VIDYA (0-1 entries in research/backlog.md). Result: two new sources logged (PLoS ONE e0160931, previously UNVERIFIED; Priskos USU 2018, VIDYA null on FXE), no item added. Why: no source gives a fixed, signed EUR/USD rule with positive evidence; the adaptive-MA family already returned NONE on dev (E054). 0 trials used.
- 2026-12-24 R897: Actions idle (last run 50511687954, recorded as E054); no backlog item ready -> refill pass (protocol step 4). Angles: Hull moving average; DEMA / TEMA; Arnaud Legoux MA (0-1 entries in research/backlog.md). Result: one new source logged (Papailias & Thomakos quantf WP01/2014), relative MA-rule differences only, no item added. Why: no source gives a fixed, signed EUR/USD rule with absolute positive evidence net of costs; MA trend family already NONE on dev (E019, E054). 0 trials used. PIPELINE BLOCKED notice (R601) not resent. Clone was on detached HEAD; checked out main. pytest 489 passed.
- 2026-12-24 R898: Actions idle (last run 50511687954, recorded as E054); no backlog item ready -> refill pass (protocol step 4). Angles: GfK German consumer climate; euro area / German industrial production; US import price index (3-6 entries in research/backlog.md). Result: one new source logged (Swegal, BLS MLR Sept 2025, invoicing-currency measurement article), no item added. Why: no source gives a fixed, signed, lagged EUR/USD rule with costs, and surprise-signed release items need consensus data we do not hold.
- 2026-12-24 R899: Actions idle (last run 50511687954, recorded as E054); no backlog item ready -> refill pass (protocol step 4). Angles: EUR/GBP lead-lag; late-December dollar seasonality; recent 2026 EUR/USD intraday predictability papers. Result: one new source logged (Low, investingLive 2026-12-04, monthly DXY seasonality, no test), no item added. Why: no source gives a fixed, signed, sub-monthly EUR/USD rule with costs; December seasonality is an annual event below the power floor and already closed. 0 trials used. pytest 489 passed.
- 2026-12-24 R900: Actions idle (last run 50511687954, recorded as E054); no backlog item ready -> refill pass (protocol step 4). Angles: NOK/SEK lead-lag; Citi economic surprise index; gold/silver ratio (2-6 entries in research/backlog.md). Result: two new sources logged (Nguyen 2017 NOK order flow; Baur-Beckmann-Czudaj 2017 relative valuation of gold), no item added. Why: no source gives a fixed, signed, daily-or-shorter EUR/USD rule with costs on data we hold. 0 trials used.
- 2026-12-24 R901: Actions idle (last run 50511687954, recorded as E054); no backlog item ready -> refill pass (protocol step 4). Angles: Awesome Oscillator; Fisher transform; Ulcer index (3-4 entries in research/backlog.md). Result: one new source logged (Shah, QuantInsti 2026, SPY only), no item added. Why: no source gives a fixed, signed, daily-or-shorter EUR/USD rule with costs on data we hold. 0 trials used.
- 2026-12-24 R902: Actions idle (last run 50511687954, recorded as E054); no backlog item ready -> refill pass (protocol step 4). Angles: ECB Consumer Expectations Survey release; NY Fed SCE release; ECB bank lending survey publication (1-8 entries in research/backlog.md). Result: one new source logged (Baumann et al., ECB EB Focus 6/2025, no FX test), no item added; no lead.
- 2026-12-24 R904: Actions idle (last run 50511687954, recorded as E054); no backlog item ready -> refill pass (protocol step 4). Angles: CME futures quarterly expiry/roll; SIFMA early-close days; Spanish/French/Italian flash CPI (0-15 entries in research/backlog.md). Result: one new source logged (CME Group 2022 roll article, descriptive only), no item added. Why: no source gives a fixed, signed, daily-or-shorter EUR/USD rule with costs on data we hold. 0 trials used.
- 2026-12-24 R905: Actions idle (last run 50511687954, recorded as E054); no backlog item ready -> refill pass (protocol step 4). Angles: Chande Momentum Oscillator; Pretty Good Oscillator; Know Sure Thing (0-1 entries in research/backlog.md). Result: one new source logged (MQL5 grid CMO EA blog, vendor, undisclosed rules), no item added. Why: no source gives a fixed, signed, daily-or-shorter EUR/USD rule with costs on data we hold. 0 trials used. pytest 489 passed.
- 2026-12-24 R906: Actions idle (last run 50511687954, recorded as E054); no backlog item ready -> refill pass (protocol step 4). Angles: HMM regime-switching intraday rule; HAR / realized-vol timing; euro stablecoin flows (0-20 entries in research/backlog.md). Result: two new sources logged (Degiannakis MPRA 80163, trades RV not spot; Cheng & Finesi ESM DP27, policy only), no item added. Why: no source gives a fixed, signed, daily-or-shorter EUR/USD rule with costs on data we hold. 0 trials used. pytest 489 passed.
- 2026-12-24 R907: Actions idle (last run 50511687954, recorded as E054); no backlog item ready -> refill pass (protocol step 4). Angles: ECB meeting accounts publication; US-German 2-year spread lead; Mass Index reversal bulge (3-5 entries each in research/backlog.md). Result: one new source logged (Shor, FXCM 2023, contemporaneous correlation only), no item added. Why: no source gives a fixed, signed, daily-or-shorter EUR/USD rule with costs on data we hold. 0 trials used. pytest 489 passed.
- 2026-12-24 R908: Actions idle (last run 50511687954, recorded as E054); no backlog item ready -> refill pass (protocol step 4). Angles: Qstick indicator; euro area flash GDP release; Balance of Power indicator (0-5 entries each in research/backlog.md). Result: no new source opened (vendor scripts, news pages, or already logged studies), no item added. Why: no source gives a fixed, signed, daily-or-shorter EUR/USD rule with costs on data we hold. 0 trials used. pytest 489 passed.
- 2026-12-24 R909: Actions idle (last run 50511687954, recorded as E054); no backlog item ready -> refill pass (protocol step 4). Angles: Japanese trade balance release; Schaff Trend Cycle; Detrended Price Oscillator (0-5 entries each in research/backlog.md). Result: no new source opened (already logged studies, vendor scripts, calendar pages), no item added. Why: no source gives a fixed, signed, daily-or-shorter EUR/USD rule with a verified basis; adding one would only inflate the trial count (CLAUDE.md rule 7).
- 2026-12-24 R910: Actions idle (last run 50511687954, recorded as E054); no backlog item ready -> refill pass (protocol step 4). Angles: Bollinger %B; rate-of-change momentum; SLOOS release (0-2 entries each in research/backlog.md). Result: two new sources logged (Schulmeister WIFO WP 291, yen/dollar, decayed; FEDS Note 2026 SLOOS, no FX), no item added. Why: no source gives a fixed, signed, daily-or-shorter EUR/USD rule with a verified basis on data we hold (CLAUDE.md rule 7). 0 trials used. pytest 489 passed.
- 2026-12-24 R911: Actions idle (last run 50511687954, recorded as E054); no backlog item ready -> refill pass (protocol step 4). Angles: EUR/USD flash-event reversal; stop-loss cascades; UK political event spillover (0-22 entries each in research/backlog.md). Result: no new source opened (already logged studies; one Financial Innovation 2024 hit unreachable, UNVERIFIED), no item added. Why: no source gives a fixed, signed, daily-or-shorter EUR/USD rule with a verified basis on data we hold (CLAUDE.md rule 7). 0 trials used. pytest 489 passed.
- 2026-12-24 R912: Actions idle (last run 50511687954, recorded as E054); no backlog item ready -> refill pass (protocol step 4). Angles: Kaufman efficiency ratio filter; EU ETS carbon price shocks; Schatz / bond-futures lead (0-5 entries each in research/backlog.md). Result: one new source logged (Chen & Gau 2022, futures-vs-spot order flow, no rule or costs; data not held), no item added. Why: no source gives a fixed, signed, daily-or-shorter EUR/USD rule with a verified basis on data we hold (CLAUDE.md rule 7). 0 trials used. pytest 489 passed.
- 2026-12-25 R913: Actions idle (last run 50511687954, recorded as E054); no backlog item ready -> refill pass (protocol step 4). Angles: European cash-equity close; Japanese life insurers' semiannual plans; equity / VIX option expiry (1-4 entries each across research/, knowledge/, agent_logs/). Result: one new source logged (Dalvi & LaFond 2026, equity options only, no FX), no item added. Why: no source gives a fixed, signed, daily-or-shorter EUR/USD rule with a verified basis on data we hold (CLAUDE.md rule 7). 0 trials used. pytest 489 passed.
- 2026-12-25 R914: Actions idle (last run 50511687954, recorded as E054); no backlog item ready -> refill pass (protocol step 4). Angles: ECB SPF release; year-end window dressing / December; Ease of Movement indicator (1-9 entries each across research/, knowledge/, agent_logs/). Result: no new source opened (press releases, vendor scripts, already logged studies; one IBKR page unreachable, UNVERIFIED), no item added. Why: no source gives a fixed, signed, daily-or-shorter EUR/USD rule with a verified basis on data we hold (CLAUDE.md rule 7). 0 trials used. pytest 489 passed.
- 2026-12-25 R915: Actions idle (last run 50511687954, recorded as E054); no backlog item ready -> refill pass (protocol step 4). Angles: €STR-SOFR overnight differential; Bloomberg Dollar Spot Index rebalance; US swap spreads; recent 2026 EUR/USD intraday evidence. Result: one new source logged (MQL5 blog 785045, vendor; EUR/USD London-fix reversal negative after costs, consistent with E007), no item added. Why: no source gives a fixed, signed, daily-or-shorter EUR/USD rule with a verified basis on data we hold that is not already tested; the protocol forbids inventing items without a verified basis. pytest 489 passed. 0 trials used.
- 2026-12-25 R916: Actions idle (last run 50511687954, recorded as E054); no backlog item ready -> refill pass (protocol step 4). Angles: Spanish / French flash CPI release; FOMC minutes release; Choppiness Index filter (least-covered terms in the keyword check). Result: one new source logged (Kansoy, Warwick WP 1436; contemporaneous minutes reaction only), no item added. Why: no source gives a fixed, signed, daily-or-shorter EUR/USD rule with a verified basis on data we hold; the minutes line is below the R090 power floor (~48 dev events). pytest 489 passed. 0 trials used.
- 2026-12-25 R917: Actions idle (last run 50511687954, recorded as E054); no backlog item ready -> refill pass (protocol step 4). Angles: retail FX client positioning; Heikin Ashi rule; Market Facilitation Index (least-covered terms in the keyword check). Result: one new source logged (Roy Trivedi, MPRA 90439; in-sample Heiken Ashi variants on EUR/USD, no costs), no item added. Why: no source gives a fixed, signed, daily-or-shorter EUR/USD rule with a verified, cost-aware basis on data we hold. pytest 489 passed. 0 trials used.
- 2026-12-25 R918: Actions idle (last run 50511687954, recorded as E054); no backlog item ready -> refill pass (protocol step 4). Angles: Challenger job-cuts release; Treasury General Account changes; Fed ON RRP usage (least-covered terms in the keyword check). Result: one new source logged (McCarthy & Snudden, RBA RDP 2025-09; monthly averages, random-walk-like bilateral rates), no item added. Why: no source gives a fixed, signed, daily-or-shorter EUR/USD rule with a verified, cost-aware basis on data we hold. pytest 489 passed. 0 trials used.
- 2026-12-25 R919: Actions idle (last run 50511687954, recorded as E054); no backlog item ready -> refill pass (protocol step 4). Angles: Accumulative Swing Index; Negative Volume Index; linear-regression-slope trend filter (least-covered terms in the keyword check). Result: one new source logged (Zaitsev arXiv physics/0607076, equities only), CXO summary of an already logged study, no item added. Why: no source opened gives a new signed, lagged EUR/USD rule testable on data we hold; padding the queue was judged worse than falling short of 2-3 items. 0 trials. Clone was on detached HEAD at origin/main; checked out main. add_repo was not available in this session; the existing clone was used. pytest 489 passed.
- 2026-12-25 R920: Actions idle (last run 50511687954, recorded as E054); no backlog item ready -> refill pass (protocol step 4). Angles: candlestick patterns; ADP employment release; point-and-figure rules (least-covered terms in the keyword check). Result: one new source logged (Orquín-Serrano, Mathematics 2020; EUR/USD candlestick patterns, net of costs below zero out of sample), no item added. Why: no source opened gives a new signed, lagged EUR/USD rule with a verified, cost-aware basis on data we hold. pytest 489 passed. 0 trials used.
- 2026-12-25 R921: Actions idle (last run 50511687954, recorded as E054); no backlog item ready -> refill pass (protocol step 4). Angles: Elder Ray bull/bear power; Darvas box breakout; Guppy multiple moving average (least-covered terms in the keyword check). Result: no new source logged (vendor scripts, already logged studies, one bot-blocked page marked UNVERIFIED); no item added; 0 trials used.
- 2026-12-25 R922: Actions idle (last run 50511687954, recorded as E054); no backlog item ready -> refill pass (protocol step 4). Angles: FX volatility-of-volatility; inside day / NR4 breakout; BTP-Bund spread lead (least-covered terms in the keyword check). Result: two new sources logged (Baraja MQL5 785451 gold inside-day blog; ING Think 2023 BTP-Bund note), neither supports a pre-registrable EUR/USD item; no item added. 0 trials used.
- 2026-12-25 R923: Actions idle (last run 50511687954, recorded as E054); no backlog item ready -> refill pass (protocol step 4). Angles: Camarilla pivots; Sunday-open / weekend gap fill; 25-delta risk reversal (least-covered terms in the keyword check). Result: one new study logged (Caporale & Plastun 2017, in-sample gap fade, overlaps closed B17/E020) plus two vendor gap pages; no item added. Why: re-cutting the closed weekend-gap line after seeing E020 would be a post-hoc variant; no other source gives a testable, cost-aware EUR/USD rule on data we hold. pytest 489 passed. 0 trials used.
- 2026-12-25 R924: Actions idle (last run 50511687954, recorded as E054); no backlog item ready -> refill pass (protocol step 4). Angles: Monday Asian / Sydney open; range-based volatility -> next-day sign; serial-correlation / streak reversal (least-covered terms in the keyword check). Result: no new source logged (broker commentary, volatility-only papers, already logged studies); no item added. pytest 489 passed. 0 trials used.
- 2026-12-25 R925: Actions idle (last run 50511687954, recorded as E054); no backlog item ready -> refill pass (protocol step 4). Angles: economic policy uncertainty; Corwin-Schultz / high-low illiquidity; 5y5y inflation-swap changes (least-covered terms in the keyword check). Result: three new sources logged (two EPU volatility-forecast papers, one realized-illiquidity paper), none supports a pre-registrable signed EUR/USD rule with data we hold; no item added.
- 2026-12-25 R926: Actions idle (last run 50511687954, recorded as E054); no backlog item ready -> refill pass (protocol step 4). Angles: internal bar strength; dual / absolute momentum; turn of the year (least-covered terms in the keyword check). Result: one new source logged (Dujava, Quantpedia 2026, equity-ETF IBS holdout, no costs, no FX); no item added. Why: no FX direction evidence with an OOS cost test (R373 bar); absolute momentum on one pair is TSMOM (E019 NONE); year-end seasonality underpowered on dev (R135). pytest 489 passed. 0 trials used.
- 2026-12-25 R927: Actions idle (last run 50511687954, recorded as E054); no backlog item ready -> refill pass (protocol step 4). Angles: MOVE index; Xetra / DAX open; Treasury term premium (least-covered terms in the keyword check). Result: four new sources logged (Serikova 2019 Xetra auctions; Dallas Fed 2026 term funding premium; Cao et al. 2017 term structure of FX predictability; IMF WP 2020/101), none supports a pre-registrable single-pair EUR/USD rule on data we hold; no item added. pytest 489 passed. 0 trials used.
- 2026-12-25 R928: Actions idle (last run 50511687954, recorded as E054); no backlog item ready -> refill pass (protocol step 4). Angles: Fed speeches; quadruple witching; ECB press-conference tone (least-covered terms in the keyword check). Result: two new sources logged (Babypips 2026-12-18 quad-witching explainer; Schmeling & Wagner JFQA 2025, now opened after earlier UNVERIFIED note), neither supports a pre-registrable signed EUR/USD rule on data we hold; no item added. pytest 489 passed. 0 trials used.
- 2026-12-25 R929: Actions idle (last run 50511687954, recorded as E054); no backlog item ready -> refill pass (protocol step 4). Angles: Connors RSI(2); pin-bar / candlestick reversal; US holiday thin liquidity (least-covered terms in the keyword check). Result: two new sources logged (Engineering Alpha hourly RSI(2) blog, gross of costs; Caginalp & Laurent 1998, equities only); no item added. Why: no verified EUR/USD direction evidence with an OOS cost test that is not already covered by NONE results (E021, E028, E035) or below the power floor.
- 2026-12-25 R930: Actions idle (last run 50511687954, recorded as E054); no backlog item ready -> refill pass (protocol step 4). Angles: ECB monetary-policy account release; crude oil -> EUR/USD lead-lag; futures quarterly roll (least-covered terms in the keyword check). Result: three new sources logged (Weber 2011, Devpura 2021, CME FX roll article), none supports a pre-registrable signed EUR/USD rule on data we hold; no item added. Clone was on detached HEAD; checked out main at origin/main. pytest 489 passed. 0 trials used.
- 2026-12-25 R931: Actions idle (last run 50511687954, recorded as E054); no backlog item ready -> refill pass (protocol step 4). Angles: zero-lag EMA crossover; gold -> EUR/USD lead; TED spread / funding liquidity (least-covered terms in the keyword check). Result: three new sources logged (Tanin et al. IRFA 2021; NYU Stern 2014 TED two-regime paper; Palenius 2014 thesis), none supports a pre-registrable signed EUR/USD rule on data we hold; two City University PDFs blocked (UNVERIFIED); no item added. Clone was on detached HEAD; checked out main and pulled. pytest 489 passed. 0 trials used.
- 2026-12-25 R932: Actions idle (last run 50511687954, recorded as E054); no backlog item ready -> refill pass (protocol step 4). Angles: Caixin / China PMI release; Stochastic RSI; US weekly jobless claims (least-covered terms in the keyword check). Result: two new sources logged (Cosgrave, Warwick Monash WP 2026/104, AUD/USD only; Sakamoto MQL5 blog 777099, hypothetical examples only), neither supports a pre-registrable signed EUR/USD rule on data we hold; no item added. Clone was on detached HEAD; checked out main and pulled. pytest 489 passed. 0 trials used.
- 2026-12-25 R933: Actions idle (last run 50511687954, recorded as E054); no backlog item ready -> refill pass (protocol step 4). Angles: Klinger volume oscillator; University of Michigan sentiment release; FOMC blackout period drift (least-covered terms in the keyword check). Result: three new sources logged (Al Moosawi MQL5 blog 785261, vendor grid EA; Fisher FXStreet 2016 preview; Glick & Leduc FRBSF WP 2015-18, contemporaneous), none supports a pre-registrable signed EUR/USD rule on data we hold; no item added. Clone was on detached HEAD; checked out main and pulled. pytest 489 passed. 0 trials used.
- 2026-12-25 R934: Actions idle (last run 50511687954, recorded as E054); no backlog item ready -> refill pass (protocol step 4). Angles: anchored / rolling VWAP mean reversion; sovereign credit rating announcements; US corporate tax payment dates (least-covered terms in the keyword check). Result: three new sources logged (TradingView VWAP script 9SEB7IHb, no backtest; Afonso-Gomes-Taamouti ECB WP 1654, no FX; Henry-Plesko-Walker 2024, no FX), none supports a pre-registrable signed EUR/USD rule on data we hold; no item added. Clone was on detached HEAD; checked out main at origin/main. pytest 489 passed. 0 trials used.
- 2026-12-25 R935: Actions idle (last run 50511687954, recorded as E054); no backlog item ready -> refill pass (protocol step 4). Angles: EU sanctions announcements; euro area balance of payments release; US TIC release (least-covered terms in the keyword check). Result: four new sources logged (Neuenkirch-Repko-Weber EJPE 2025; Eichengreen et al. Economic Policy 2023; ECB BoP press release; Burbau CME 2026-12-24), none supports a pre-registrable signed EUR/USD rule on data we hold; no item added. Clone was on detached HEAD; checked out main and pulled. pytest 489 passed. 0 trials used.
- 2026-12-25 R936: Actions idle (last run 50511687954, recorded as E054); no backlog item ready -> refill pass (protocol step 4). Angles: ECB Forum on Central Banking (Sintra); US ISM services PMI release; Richmond Fed survey release (least-covered terms in the keyword check). Result: one new source logged (Menghani FXStreet 2019 preview, n=5 unsigned averages, no test); no item added. Why: no signed EUR/USD direction evidence with OOS and costs; release-surprise tests remain blocked on a consensus calendar (B6).
- 2026-12-26 R937: Actions idle (last run 50511687954, recorded as E054); no backlog item ready -> refill pass (protocol step 4). Angles: lagged VIX spike -> next-day EUR/USD; Fed ON RRP usage -> dollar; GBP/USD -> EUR/USD intraday lead-lag (least-covered terms in the keyword check). Result: four new sources logged (Eeso 2025; Fazio-Spohn 2026; Chen 2007; Huang-O'Neill-Ranaldo-Yu FCA OP63 2023); no item added. Why: no source opened gives a new signed, lagged EUR/USD rule testable on data we hold; padding the queue was judged worse than falling short of "add 2-3 items". 0 trials. The R601 PIPELINE BLOCKED notice and the R775 B12 data-source question still await a human decision; not resent. A durable data copy is still needed before 2027-02-05. Clone was on detached HEAD; checked out main. add_repo was not available in this session; the existing clone was used. pytest 489 passed.
- 2026-12-26 R938: Actions idle (last run 50511687954, recorded as E054); no backlog item ready -> refill pass (protocol step 4). Angles: Japanese public holidays -> EUR/USD; FX option-expiry pinning at the 10:00 NY cut; BTP-Bund spread -> next-day EUR/USD (least-covered terms in the keyword check). Result: three new sources logged (hw.online 2026; Carr, Euromoney 2010; Pesole, ING 2023), all commentary; no item added. Why: no source gives a signed, lagged, tested EUR/USD rule on data we hold; padding the queue was judged worse than falling short of "add 2-3 items". 0 trials. The R601 PIPELINE BLOCKED notice and the R775 B12 data-source question still await a human decision; not resent. A durable data copy is still needed before 2027-02-05. Clone was on detached HEAD; checked out main. add_repo was not available in this session; the existing clone was used. pytest 489 passed.
- 2026-12-26 R939: Actions idle (last run 50511687954, recorded as E054); no backlog item ready -> refill pass (protocol step 4). Angles: euro area HICP flash release -> intraday EUR/USD; French / German elections -> euro; Ehlers Hilbert-transform cycle indicator (least-covered terms in the keyword check). Result: three new sources logged (Dua, FXStreet 2026; Bruzzese, Liège 2025; Alexis, MQL5 2026); no item added. Why: no source gives a signed, lagged, tested EUR/USD rule on data we hold; padding the queue was judged worse than falling short of "add 2-3 items". 0 trials. The R601 PIPELINE BLOCKED notice and the R775 B12 data-source question still await a human decision; not resent. A durable data copy is still needed before 2027-02-05. add_repo was not available in this session; the existing clone was used (checked out main from detached HEAD).
- 2026-12-26 R940: Actions idle (last run 50511687954, recorded as E054); no backlog item ready -> refill pass (protocol step 4). Angles: QQE indicator; Ease of Movement indicator; PBoC CNY fixing -> EUR/USD (least-covered terms in the keyword check). Result: three new sources logged (LuxAlgo QQE page; Kolkova, IJEK 2017; Canteiro, ISCTE-IUL 2025); no item added. Why: no source gives a signed, lagged, tested EUR/USD rule on data we hold; padding the queue was judged worse than falling short of "add 2-3 items". 0 trials. The R601 PIPELINE BLOCKED notice and the R775 B12 data-source question still await a human decision; not resent. A durable data copy is still needed before 2027-02-05. add_repo was not available in this session; the existing clone was used (checked out main from detached HEAD).
- 2026-12-26 R941: Actions idle (last run 50511687954, recorded as E054); no backlog item ready -> refill pass (protocol step 4). Angles: Bollinger squeeze breakout; European public holidays; Stochastic Momentum Index -> EUR/USD. Result: added B68 (H1 Bollinger squeeze breakout, fixed rule from Al-murad, MQL5 blog 785107, 2026-12-16) as `ready`, and B68v as `parked` until earned. Why: first squeeze source with a fully specified signed rule, a holdout and spread; dev 2015-2020 predates the author's data, so it is a clean, one-trial test of a fixed rule; prior stays low (vendor source, breakout relatives E004/E048 NONE). Only one item added: the other two angles gave nothing usable; padding judged worse than falling short of 2-3. 0 trials. The R601 PIPELINE BLOCKED notice and the R775 B12 data-source question still await a human decision; not resent. A durable data copy is still needed before 2027-02-05. add_repo was not available in this session; the existing clone was used (checked out main from detached HEAD).
- 2026-12-26 R942: Actions idle (last run 50511687954, recorded as E054); top `ready` item B68 -> pre-registered as E055 (protocol step 3). Why: only ready item; fixed published rule on existing bars, dev predates the source's data. Rule and parameters unchanged from the R941 draft; details fixed before data: entry minute's high/low count for stop/target, stop gap fills at minute open, target fills at its level (SPEC 4), time exit counts valid H1 bars, overlap judged on the signal stamp, exits in roll/wide spread kept. Queued on research-batch, dev only. 0 trials until it runs. The R601 notice and the R775 B12 question still await a human decision; not resent. A durable data copy is still needed before 2027-02-05. Clone was on detached HEAD; checked out main; add_repo was not available in this session. pytest 500 passed.
- 2026-12-26 R943: run 51903571367 (E055) completed; outputs (commit ee431e3) were unrecorded -> collect (protocol priority 1). Applied the pre-registered B68 rule exactly: n 656 >= 300, mean +2.112 > 1.0 but CI (-1.752, 6.029) includes 0 and p 0.1442 >= 0.05 -> not SIGNAL, not WEAK -> NONE. B68 `done`; B68v closed unearned, 0 trials (only SIGNAL earns val). Not a lead (no SIGNAL; positive net at SPEC 4 and x1.5 does not count without it). Trials dev 265, val 9, total 274. Headline figures recomputed from E055_trades.csv and match. Clone was on detached HEAD; checked out main; add_repo was not available in this session. pytest 500 passed.
- 2026-12-26 R944: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: Turnaround Tuesday on EUR/USD; Gartley / harmonic patterns; Williams Alligator (least-covered terms in the keyword check). Result: three new sources logged (Ermolov, MQL5 2026; Bednarz, SGH 2019; Moore, LiberatedStockTrader 2025); no item added. Why: the only fixed EUR/USD rule found (Turnaround Tuesday) is already negative in its source over a window covering most of dev; the others are discretionary or weekly-only. Padding the queue was judged worse than falling short of "add 2-3 items". 0 trials. Pending human questions (R601 PIPELINE BLOCKED notice, R775 B12 data source) not resent.
- 2026-12-26 R945: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: Murrey Math lines; fractal dimension index filter; Good Friday / Easter thin liquidity -> EUR/USD (least-covered terms in the keyword check). Result: two new sources logged (RoboForex Team, FXStreet 2020; Sengezer, FXStreet 2025); no item added. Why: no source gives a tested, fixed, signed rule; fractal filter already tested (E054 NONE); holiday dates too few for the power floor. Padding the queue was judged worse than falling short of "add 2-3 items". 0 trials. Pending human questions (R601 PIPELINE BLOCKED notice, R775 B12 data source) not resent.
- 2026-12-26 R946: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: Larry Williams volatility breakout; German Bund auction results; CFTC COT positioning -> EUR/USD (least-covered terms in the keyword check, COT/Bund as cross-checks). Result: two new sources logged (Maroa, MQL5 article 20862, 2026; WH SelfInvest strategy page); no item added. Why: no EUR/USD figures, no costs or holdout, and the breakout family is already NONE three times; Bund and COT angles gave only already logged or headline sources. Padding the queue was judged worse than falling short of "add 2-3 items". 0 trials. Pending human questions (R601 PIPELINE BLOCKED notice, R775 B12 data source) not resent. Clone was on detached HEAD; checked out main; add_repo was not available in this session. pytest 500 passed.
- 2026-12-26 R947: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: three white soldiers candlestick pattern; DeMarker indicator; Swiss National Bank announcements -> EUR/USD (least-covered terms in the keyword check). Result: three new sources logged (Golubev, MQL5 2014; QuantifiedStrategies DeMarker page; Panthaki, LSE FMG DP 550, 2005); no item added. Why: the only fixed EUR/USD rule found is in-sample, cost-free, mixed across pairs and would give about 250 dev trades, below the 300-trade power floor; the other two angles gave no directional EUR/USD evidence. Padding the queue was judged worse than falling short of "add 2-3 items". 0 trials. Pending human questions (R601 PIPELINE BLOCKED notice, R775 B12 data source) not resent. Clone was on detached HEAD; checked out main; add_repo was not available in this session. pytest 500 passed.
- 2026-12-26 R948: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: Ehlers Center of Gravity oscillator; US GDP advance release; opening gap / fair value gap fill -> EUR/USD (least-covered terms in the keyword check). Result: two new sources logged (Python in Plain English CG article, 2020; Forex Tester FVG page); no item added. Why: no source gives a tested, fixed, signed rule with returns; the FVG figures are fill rates on our val block; oscillator and gap families already NONE. Padding the queue was judged worse than falling short of "add 2-3 items". 0 trials. Pending human questions (R601 PIPELINE BLOCKED notice, R775 B12 data source) not resent. Clone was on detached HEAD; checked out main; add_repo was not available in this session. pytest 500 passed.
- 2026-12-26 R949: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: initial balance breakout; FOMC minutes release; inside bar breakout -> EUR/USD (least-covered terms in the keyword check). Result: three new sources logged (Ermolov, MQL5 blog 771362, 2026; Baraja, MQL5 blog 786017, 2026; Unger Academy 2022); no item added. Why: no source gives a fixed, signed EUR/USD rule with net returns; the one cost-inclusive test is gold-only and carried by one year; breakout families already NONE. Padding the queue was judged worse than falling short of "add 2-3 items". 0 trials. Pending human questions (R601 PIPELINE BLOCKED notice, R775 B12 data source) not resent. Clone was on detached HEAD; checked out main; add_repo was not available in this session. pytest 500 passed.
- 2026-12-26 R950: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: WaveTrend oscillator; morning star / harami candlestick patterns; Friday afternoon / weekend position squaring -> EUR/USD (least-covered terms in the keyword check). Result: three new sources logged (Dots3Red and grieto TradingView scripts; MQL5 forum 522537); no item added. Why: the scripts give no figures; the one holdout-with-spread candlestick study finds no edge in 269 of 279 tests and does not name its single EURUSD survivor; the Friday angle gave only already logged sources. Padding the queue was judged worse than falling short of "add 2-3 items". 0 trials. Pending human questions (R601 PIPELINE BLOCKED notice, R775 B12 data source) not resent. Clone was on detached HEAD; checked out main; add_repo was not available in this session. pytest 500 passed.
- 2026-12-26 R951: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: Polarized Fractal Efficiency; Ichimoku Tenkan/Kijun cross; mid-month / intra-month flows -> EUR/USD (least-covered terms in the keyword check). Result: three new sources logged (HPotter TradingView PFE script; Murtazin, AlgoEdge Insights 2026; Longmore, FXEmpire 2026); no item added. Why: no source gives a tested, fixed, signed EUR/USD rule with returns; the one holdout test is SPY-only, cost-free and loses to buy-and-hold; fractal-efficiency filter already NONE. Padding the queue was judged worse than falling short of "add 2-3 items". 0 trials. Pending human questions (R601 PIPELINE BLOCKED notice, R775 B12 data source) not resent. Clone was on detached HEAD; checked out main; add_repo was not available in this session. pytest 500 passed.
- 2026-12-26 R952: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: New York 17:00 close; linear regression slope trend rule; currency momentum crashes -> EUR/USD (least-covered terms in the keyword check). Result: three new sources logged (ZeroDayGray TradingView script fkcimtDk; Lemon, DailyForex 2017; Byrne-Sakemoto, MPRA 99497, 2020), one hit UNVERIFIED (not opened); no item added. Why: no source gives a tested, fixed, signed EUR/USD rule with returns; the weekly regression rule has no figures and would fall below the power floor; the momentum paper is cross-sectional monthly G10.
- 2026-12-26 R953: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: Elder triple screen; euro area flash PMI release; Rainbow / fan of moving averages -> EUR/USD (least-covered terms in the keyword check). Result: three new sources logged (BabyPips forum thread 37362; XTB 2024-01-02; Forex Tester fan-of-MA page); no item added. Why: no source gives a measured, cost-inclusive EUR/USD result; the one fixed rule trades ~11 times a year (below the power floor); PMI angle gave only news and already logged papers; MA trend family already NONE. Padding the queue was judged worse than falling short of "add 2-3 items". 0 trials. Pending human questions (R601 PIPELINE BLOCKED notice, R775 B12 data source) not resent. Clone was on detached HEAD; checked out main; add_repo was not available in this session. pytest 500 passed.
- 2026-12-26 R954: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: Random Walk Index; ECB President speeches; Bitcoin lead-lag -> EUR/USD (least-covered terms in the keyword check). Result: three new sources logged (TradingView randomwalkindex listing; Eross et al. RIBAF 2019; Cevik et al. Ann. Oper. Res. 2022); no item added. Why: no source gives a measured EUR/USD result; the speech angle returned only an already logged ECB blog; Bitcoin papers test no fiat FX and Bitcoin data is not in the repo. Padding the queue was judged worse than falling short of "add 2-3 items". 0 trials. Pending human questions (R601 PIPELINE BLOCKED notice, R775 B12 data source) not resent. add_repo was not available in this session; existing clone on main reused. pytest 500 passed.
- 2026-12-26 R955: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: three black crows / shooting star candlesticks; EUR/USD cross-currency basis; Philadelphia Fed manufacturing release -> EUR/USD (least-covered terms in the keyword check). Result: four new sources logged (The Rogue Quant 2025; GuilleMustafa TradingView script; Du-Hebert-Huber NBER w26009; Elam, FXStreet 2018); no item added. Why: no source gives a measured, signed, cost-inclusive EUR/USD result; the shooting-star test is net negative across futures; the basis paper prices CIP trades, not spot direction, and basis data is not in the repo; the Philly Fed page is unsigned over five releases. Padding the queue was judged worse than falling short of "add 2-3 items". 0 trials. Pending human questions (R601 PIPELINE BLOCKED notice, R775 B12 data source) not resent. add_repo was not available in this session; existing clone on main reused. pytest 500 passed.
- 2026-12-26 R956: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: Hikkake pattern; Kase Peak Oscillator; marubozu candlestick -> EUR/USD (least-covered terms in the keyword check). Result: three new sources logged (Bulkowski Hikkake page; Kase Peak Oscillator PDF; Moore, Liberated Stock Trader 2025); no item added. Why: no source gives a measured, signed, cost-inclusive EUR/USD result; all are stock-only or untested descriptions. Padding the queue was judged worse than falling short of "add 2-3 items". 0 trials. Pending human questions (R601 PIPELINE BLOCKED notice, R775 B12 data source) not resent. add_repo was not available in this session; existing clone on main reused. pytest 500 passed.
- 2026-12-26 R957: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: FX option risk reversal; head-and-shoulders; flag pattern / turn-of-the-year -> EUR/USD (least-covered terms in the keyword check). Result: two new sources logged (BSIC 2026-11-29 EUR/USD skew; Chang & Osler EJ 1999 / NY Fed SR4); no item added. Why: the risk-reversal source finds no spot predictability and needs option data; H&S evidence is pre-euro, abstract-only and dominated by simpler rules; flag and December hits were tutorials or unopened broker notes, and a monthly effect is below the power floor. Padding the queue was judged worse than falling short of "add 2-3 items". 0 trials. Pending human questions (R601 PIPELINE BLOCKED notice, R775 B12 data source) not resent. add_repo was not available in this session; existing clone on main reused. pytest 500 passed.
- 2026-12-26 R958: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: Chandelier exit; stop hunt / liquidity sweep reversal; Twiggs Money Flow -> EUR/USD (least-covered terms in the keyword check). Result: three new sources logged (Quant Factory Medium YouTube #3; Hill, StockCharts 2016; TradingView GoeqO1ev); no item added. Why: no source gives a measured, signed, cost-inclusive EUR/USD result; the Chandelier tests are crypto (negative) and equity (in-sample); the sweep script has no figures and the false-break family is already covered; Twiggs hits were indicator listings. Padding the queue was judged worse than falling short of "add 2-3 items". 0 trials. Pending human questions (R601 PIPELINE BLOCKED notice, R775 B12 data source) not resent. add_repo was not available in this session; clone was on detached HEAD, checked out main. pytest 500 passed.
- 2026-12-26 R959: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: Waddah Attar Explosion; Ehlers SuperSmoother; Dow Theory -> EUR/USD (least-covered terms in the keyword check). Result: three sources logged (StrategyQuant WAE listing; TASC Traders' Tips 2025-06; Lancinha Cardoso ISCTE 2019); no item added. Why: no source gives a measured, signed, cost-inclusive EUR/USD result; padding the queue was judged worse than falling short of "add 2-3 items". 0 trials. Pending human decisions unchanged (OOS use for parked items; durable data copy before 2027-02-05).
- 2026-12-26 R960: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: UT Bot; Nadaraya-Watson envelope; Elder Ray Bull/Bear Power -> EUR/USD (least-covered terms in the keyword check). Result: two sources logged (Manashti MQL5 blog 784942; quant-study-notes turtle soup); no item added. Why: no source gives a measured, signed, cost-inclusive EUR/USD edge (the one EURUSD figure is profit factor 1.01); padding the queue was judged worse than falling short of "add 2-3 items". 0 trials. Pending human decisions unchanged (OOS use for parked items; durable data copy before 2027-02-05).
- 2026-12-27 R961: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: Gartley/Bat harmonic patterns; BTP-Bund (Italian) spread; HalfTrend -> EUR/USD (least-covered terms in the keyword check). Result: six sources logged (WilliamSurya TradingView MZSdHs7Y; Moore bat-pattern page; Istrefi & Szczerbowicz BdF blog 237; Bahaj UCL 2018; TradingView 79ZnCZz4; EA31337 gist); no item added. Why: no source gives a measured, signed, cost-inclusive EUR/USD edge with a holdout; the spread-euro link is contemporaneous only; padding the queue was judged worse than falling back to another refill.
- 2026-12-27 R962: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: Ehlers Cyber Cycle; Three Drives pattern; abandoned baby candlestick -> EUR/USD (least-covered terms in the keyword check). Result: three sources logged (Tr0sT TradingView yrCo4RtN; Mruk Take Profit Trader's App 2026-04-17; Bennett Volity abandoned-baby page); no item added. Why: no source gives a fixed, measured, signed, cost-inclusive EUR/USD edge with a holdout (the one EURUSD figure is 19 hand-identified H4 setups from an affiliate publisher); padding the queue was judged worse than falling back to another refill. 0 trials. add_repo not available; existing clone reused (was detached HEAD, checked out main). pytest 500 passed.
- 2026-12-27 R963: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: Ehlers Decycler/Roofing filter; STARC bands; three line break -> EUR/USD (least-covered terms in the keyword check). Result: three sources logged (RC-Tools TradingView 1hUjsWYV; SentimenTrader STARC page; Mizuki32 TradingView 7wgvQ883); no item added. Why: no source gives a fixed, measured, signed, cost-inclusive EUR/USD edge with a holdout (the one EURUSD figure is a profit factor the author himself calls unreliable, with no trade count); padding the queue was judged worse than another refill. 0 trials. Existing clone reused (was detached HEAD, checked out main). pytest 500 passed.
- 2026-12-27 R964: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: cup-and-handle; Ehlers Instantaneous Trendline; wedge / rising-falling three methods -> EUR/USD (least-covered terms in the keyword check). Result: three sources logged (Mackey LuxAlgo cup-and-handle page; Quantified Strategies repost Elite Trader 374341; Titan FX three-methods page); no item added. Why: no source gives a fixed, measured, signed, cost-inclusive EUR/USD edge with a holdout (the only test of the trendline rule fails on ES/SPY in- and out-of-sample); padding the queue with untestable or already-NONE families would only spend trials.
- 2026-12-27 R965: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: Andrews pitchfork; Vertical Horizontal Filter; US Treasury auctions -> EUR/USD (least-covered terms in the keyword check). Result: three sources logged (FOREX.COM pitchfork course page; HPotter TradingView 9t7qidqL; Sakamoto MQL5 blog 777097), Krohn et al. re-surfaced (already covered by B40/B41); no item added. Why: no source gives a fixed, measured, signed, cost-inclusive EUR/USD edge with a holdout (pitchfork pivots are discretionary); padding the queue with untestable families would only spend trials.
- 2026-12-27 R966: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: Wolfe Wave; MESA Adaptive Moving Average (MAMA/FAMA); outside bar breakout -> EUR/USD (least-covered terms in the keyword check). Result: three sources logged (Bulkowski Wolfe Wave page; everget TradingView qS1WE39C; Kimura Trading Heroes 2015-10-21); no item added. Why: no source gives a fixed, measured, signed, cost-inclusive EUR/USD edge with a holdout (the one EURUSD figure is an in-sample weekly manual test with discretionary exits whose own re-run more than halved the result); padding the queue with untestable families would only spend trials. Existing clone reused (was detached HEAD, checked out main).
- 2026-12-27 R967: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: Squeeze Momentum (LazyBear); Quasimodo pattern; Accelerator Oscillator -> EUR/USD (least-covered terms in the keyword check). Result: three sources logged (PickMyTrade squeeze blog 2025-11-24; TradingFinder TradingView 7WpyJVvp; EA31337 gist a3bdfd78); no item added. Why: no source gives a fixed, measured, signed, cost-inclusive EUR/USD edge with a holdout (the only EURUSD figure is one month, PF 0.77, a different indicator set); padding the queue would spend trials without a mechanism or prior evidence.
- 2026-12-27 R968: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: Chande Kroll stop; Tirone levels; tweezer top/bottom -> EUR/USD (least-covered terms in the keyword check). Result: three sources logged (LuxAlgo Tirone page; Nguyen MQL5 blog 767587; wernert95 TradingView eQBrIs2c); no item added. Why: no source gives a fixed, measured, signed, cost-inclusive EUR/USD edge with a holdout; padding the queue with untestable families would only spend trials. Note: backlog header trial count still reads dev 264 / total 273 while run logs since E055 (R943) use dev 265 / total 274; header not rewritten here (append-only), flagged for the next experiment run to update. Existing clone reused (was detached HEAD, checked out main).
- 2026-12-27 R969: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: Elder Impulse System; point-and-figure; Laguerre RSI -> EUR/USD (least-covered terms not already closed). Result: four sources logged (MQL5 forum 180737; MQL5 blog 773192; Anderson QUT P&F draft; TradingView vWG3tMJh); no item added. Why: no source gives a fixed, measured, signed, cost-inclusive EUR/USD edge with a holdout; adding untestable families would only spend trials. Backlog header trial count still flagged (dev 264/total 273 vs 265/274) for the next experiment run. Existing clone reused (was detached HEAD, checked out main).
- 2026-12-27 R970: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: Woodie / floor pivot points; Relative Vigor Index; Kagi chart -> EUR/USD (least-covered terms in the keyword check). Result: three sources logged (WH SelfInvest EUR/USD Pivot system; MQL5 blog 768234; Backtrex Turtle EUR/USD); no item added. Why: no source gives a fixed, measured, signed, cost-inclusive EUR/USD edge with a holdout (the one fixed EUR/USD figure is negative, PF 0.94); padding the queue would only spend trials. Backlog header trial count still flagged (dev 264/total 273 vs 265/274) for the next experiment run. Existing clone reused (was detached HEAD, checked out main). pytest 500 passed.
- 2026-12-27 R971: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: Disparity Index; Williams fractals breakout; hammer candlestick -> EUR/USD (least-covered terms in the keyword check). Result: three sources logged (Codex Medium Disparity Index; ProRealCode fractal breakout thread p6; Liberated Stock Trader hammer test); no item added. Why: no source gives a fixed, measured, signed, cost-inclusive EUR/USD edge with a holdout; padding the queue would only spend trials. Backlog header trial count still flagged (dev 264/total 273 vs 265/274) for the next experiment run. Existing clone reused (was detached HEAD, checked out main).
- 2026-12-27 R972: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: Demand Index; Intraday Intensity; Ehlers Sine Wave -> EUR/USD (least-covered terms in the keyword check). Result: two sources logged (Enlightened Stock Trading Demand Index page; QuantConnect forum 940); no item added. Why: no source gives a fixed, measured, signed, cost-inclusive EUR/USD edge with a holdout; padding the queue would only spend trials. Backlog header trial count still flagged (dev 264/total 273 vs 265/274) for the next experiment run. Existing clone reused (was detached HEAD, checked out main). pytest 500 passed.
- 2026-12-27 R973: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: Stoller STARC bands; Projection Oscillator; Schwager Volatility Ratio -> EUR/USD (least-covered terms in the keyword check). Result: three sources logged (ProRealCode Projection Oscillator page; ProRealCode EURUSD volatility breakout; QuantInsti EPAT trend-following project); no item added. Why: the only fixed EUR/USD rule found has no measured figures and belongs to a breakout family already NONE on dev; the only measured EURUSD figure is TSMOM, already tested (E019 NONE). Padding the queue would only spend trials. 0 trials. Pending human questions (R601 PIPELINE BLOCKED notice, R775 B12 data source) not resent. Clone was on detached HEAD; checked out main; add_repo was not available in this session. pytest 500 passed.
- 2026-12-27 R974: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: Dorsey Inertia indicator; dragonfly/gravestone doji; three inside up/down -> EUR/USD (least-covered terms in the keyword check). Result: three sources logged (InertiaSystems TradingView 7KIjZq8K; Liberated Stock Trader dragonfly doji; Kaabar Substack 2-1-2); no item added. Why: no source gives a fixed, measured, signed, cost-inclusive EUR/USD edge with a holdout; padding the queue would only spend trials. Backlog header trial count still flagged (dev 264/total 273 vs 265/274) for the next experiment run. Clone was on detached HEAD; checked out main; add_repo not available in this session. pytest 500 passed.
- 2026-12-27 R975: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: Trend Intensity Index; Blau Ergodic oscillator; Chaikin Oscillator -> EUR/USD (least-covered terms in the keyword check). Result: three sources logged (Pee S&C TII; HPotter TradingView fXyNKbTv; FXOpen TradingView FsE1yQ4l); no item added. Why: the only measured source is a pre-euro daily futures trend rule with no holdout, in a family already NONE (E019); padding the queue would only spend trials. 0 trials. Clone was on detached HEAD; checked out main; add_repo not available in this session. pytest 500 passed.
- 2026-12-27 R976: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: Chande Forecast Oscillator; Standard Error Bands; Raschke Holy Grail -> EUR/USD (least-covered terms in the keyword check). Result: three sources logged (TradingView xsLdMJyT; TradingView DAHFic0E; MQL5 article 24280); no item added. Why: no source gives a measured, cost-inclusive EUR/USD result with a holdout; the one EURUSD-specific rule (RaschkeEA H4) reports no backtest and would give too few trades for the dev power floor. 0 trials. Clone was on detached HEAD; checked out main; add_repo not available in this session. pytest 500 passed.
- 2026-12-27 R977: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: Acceleration Bands; Relative Momentum Index; WaveTrend -> EUR/USD (least-covered terms in the keyword check). Result: four sources logged (DayTrading.com Acceleration Bands; ForexOp EURUSD_Breakout tester report and product page; TradingView gYZ1PPNy); no item added. Why: the only measured EUR/USD figure (ForexOp M5, PF 1.99) is a vendor in-sample test of an EA with undisclosed rules on an open-prices-only model, so it cannot be pre-registered, and its family (squeeze breakout) is already NONE (E055). 0 trials. Clone was on detached HEAD; checked out main; add_repo not available in this session. pytest 500 passed.
- 2026-12-27 R978: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: Chaikin Volatility; Psychological Line; zero-lag EMA crossover -> EUR/USD (least-covered terms in the keyword check). Result: three sources logged (MQL5 article 14775; Kaabar Substack PSY; MQL5 article 16758); no item added. Why: the only EURUSD figures are a one-year 2023 test (outside dev, no costs, no holdout) and a 42-trade daily cross with no costs; neither gives a fixed, cost-inclusive rule with a holdout, and padding the queue would only spend trials. 0 trials. Clone was on detached HEAD; checked out main; add_repo not available in this session. pytest 500 passed.
- 2026-12-27 R979: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: Inverse Fisher Transform RSI; DeMark Range Expansion Index; Sentiment Zone Oscillator -> EUR/USD (least-covered terms in the keyword check, all 0). Result: four sources logged (Szabo FX NN paper; TradesViz 4d524214; ProRealCode TD REI; thinkorswim SentimentZone); no item added. Why: no source gives a fixed, measured, signed, cost-inclusive EUR/USD edge with a holdout; padding the queue would only spend trials. 0 trials. Clone was on detached HEAD; checked out main; add_repo not available in this session. pytest 500 passed.
- 2026-12-27 R980: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: Price Momentum Oscillator; Elder SafeZone; Jurik MA -> EUR/USD (least-covered terms in the keyword check). Result: five sources logged (thinkorswim PMOStrat; MQL5 blog 767926 UNVERIFIED; LuxAlgo SafeZone; TradingView NMjYOOqi; MQL5 forum 173010 p40); no item added. Why: no source gives a fixed, measured, cost-inclusive EUR/USD edge with a holdout; padding the queue would only spend trials. 0 trials. Clone was on detached HEAD; checked out main; add_repo not available in this session. pytest 500 passed.
- 2026-12-27 R981: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: Raschke Momentum Pinball; Crabel opening-range breakout; Rate of Change -> EUR/USD (least-covered terms in the keyword check). Result: three sources logged (TradingView 6GBcsAQ6; Backtests Not Signals ORB; MQL5 blog 771482); no item added. Why: no source gives a fixed, measured, cost-inclusive EUR/USD edge with a holdout; the one large FX test (28-pair currency-strength momentum) is net negative in-sample; padding the queue would only spend trials. 0 trials. Clone was on detached HEAD; checked out main; add_repo not available in this session. pytest 500 passed.
- 2026-12-27 R982: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: Chande Dynamic Momentum Index; Bressert double smoothed stochastic; Holt-Winters / exponential smoothing forecast -> EUR/USD (least-covered terms in the keyword check, all 0). Result: two new sources logged (TradingView kZczzM7I; TradingView 1ufNYwM1) plus a re-check of Papatsimpas et al. 2020; no item added. Why: no source gives a fixed, measured, cost-inclusive EUR/USD edge with a holdout; padding the queue would only spend trials. 0 trials. Clone was on detached HEAD; checked out main; add_repo not available in this session. pytest 500 passed.
- 2026-12-27 R983: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: Kairi Relative Index; Wilder Accumulative Swing Index; pin bar -> EUR/USD (least-covered terms in the keyword check). Result: four new sources logged (HaasOnline Kairi; BabyPips indicators page; Trading Heroes pin bar; MQL5 blog 779662); no item added. Why: no source gives a fixed, measured, cost-inclusive EUR/USD edge with a holdout; the one properly split test (EMA 20/60) decays to PF 0.96 in its holdout; padding the queue would only spend trials. Backlog header trial count corrected to include E055 (dev 265, total 274, matching the run log). 0 trials. Clone was on detached HEAD; checked out main. pytest 500 passed.
- 2026-12-27 R984: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: Trend Trigger Factor; TTM Trend; Belkhayate centre of gravity -> EUR/USD (least-covered terms in the keyword check). Result: two new sources logged (TradingView WY8TyXAJ; WH SelfInvest Belkhayate page); no item added. Why: no source gives a fixed, measured, cost-inclusive EUR/USD edge with a holdout; the Belkhayate bands repaint, so any test would need look-ahead; padding the queue would only spend trials. 0 trials. Clone was on detached HEAD; checked out main; add_repo not available in this session. pytest 500 passed.
- 2026-12-28 R985: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: Price Volume Trend; zero-lag EMA; point-and-figure -> EUR/USD (least-covered terms in the keyword check). Result: two new sources logged (TradingView 6m13Zniw; TradingView wfPimIe0) plus one UNVERIFIED Warwick PDF that could not be opened; no item added. Why: no source gives a fixed, measured, cost-inclusive EUR/USD edge with a holdout; padding the queue would only spend trials. 0 trials. Clone was on detached HEAD; checked out main; add_repo not available in this session. pytest 500 passed.
- 2026-12-28 R986: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: KDJ; Coral Trend; Range Filter -> EUR/USD (least-covered terms in the keyword check). Result: three new sources logged (Liberated Stock Trader KDJ; FMZ 440971; TradingView VEPWBEmF); no item added. Why: no source gives a fixed, measured, cost-inclusive EUR/USD edge with a holdout; padding the queue would only spend trials. 0 trials. Clone was on detached HEAD; checked out main; add_repo not available in this session. pytest 500 passed.
- 2026-12-28 R987: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: Fractal Chaos Bands; Chop Zone; forward/swap points -> EUR/USD (least-covered terms in the keyword check). Result: two new sources logged (TradingView YE3wLwsR; TradingView GrP0zABg) plus the Darvas & Schepp JIMF 2024 full text (upgrades R215 abstract entry); no item added. Why: no source gives a fixed, measured, cost-inclusive EUR/USD edge with a holdout; the forward-rate model is monthly (below the R090 power floor) and needs yield data not in the repo; padding the queue would only spend trials. 0 trials.
- 2026-12-28 R988: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: R-Breaker; Dual Thrust; Gopalakrishnan Range Index -> EUR/USD (least-covered terms in the keyword check). Result: three new sources logged (QuantConnect Dual Thrust page; TradingView 89qjkiB1; ProRealCode reply 107123); no item added. Why: no source gives a fixed, measured, cost-inclusive EUR/USD edge with a holdout; breakout family already NONE; padding the queue would only spend trials. 0 trials. Clone was on detached HEAD; checked out main; add_repo not available in this session. pytest 500 passed.
- 2026-12-28 R989: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: Intraday Momentum Index; Stiffness indicator; moving average ribbon -> EUR/USD (least-covered terms in the keyword check). Result: two new sources logged (Traders' Tips S&C 2018-11 Stiffness; TradingView kZn4HM2O); one hit UNVERIFIED; no item added. Why: no source gives a fixed, measured, cost-inclusive EUR/USD edge with a holdout; padding the queue would only spend trials. 0 trials. Clone was on detached HEAD; checked out main; add_repo not available in this session. pytest 500 passed.
- 2026-12-28 R990: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: Gann Hi-Lo Activator; Pring Special K; Ehlers Correlation Trend Indicator -> EUR/USD (least-covered terms in the keyword check). Result: three new sources logged (TradingView PyFdxzcj; TradingView CpP23CQM; Ehlers CTI PDF); no item added. Why: no source gives a fixed, measured, cost-inclusive EUR/USD edge with a holdout; padding the queue would only spend trials. 0 trials. Clone was on detached HEAD; checked out main; add_repo not available in this session. pytest 500 passed.
- 2026-12-28 R991: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: True Strength Index; anchored VWAP; NFP pre-release drift -> EUR/USD (least-covered terms in the keyword check). Result: two new sources logged (MQL5 blog 785680; TradingView muhhiXQs); no item added. Why: no source gives a fixed, measured, cost-inclusive EUR/USD edge with a holdout; NFP family already covered (B12 blocked, Robot Wealth drift is look-ahead); padding the queue would only spend trials. 0 trials. Clone was on detached HEAD; checked out main; add_repo not available in this session.
- 2026-12-28 R992: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: ICT Silver Bullet; AB=CD harmonic; Ehlers Super Smoother -> EUR/USD (least-covered terms in the keyword check). Result: three new sources logged (Backtrex Silver Bullet page; TradingView TWSr0hGH; TradingView meGkldvn); no item added. Why: no source gives a fixed, measured, cost-inclusive EUR/USD edge with a holdout; padding the queue would only spend trials. 0 trials. Clone was on detached HEAD; checked out main; add_repo not available in this session. pytest 500 passed.
- 2026-12-28 R993: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: tasuki gap; stick sandwich; Ehlers Trendflex -> EUR/USD (least-covered terms in the keyword check). Result: one new source logged (Quanta 72 Substack candlestick backtest); one page UNVERIFIED (bot check); no item added. Why: no source gives a fixed, measured, cost-inclusive EUR/USD effect with a holdout; candlestick family already NONE. 0 trials used.
- 2026-12-28 R994: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: ICT breaker block; golden cross; LSTM -> EUR/USD (least-covered terms in the keyword check). Result: two new sources logged (Backtrex breaker block page; Offbeat Forex ICT backtest); no item added. Why: no source gives a fixed, measured, cost-inclusive EUR/USD edge with a holdout; the only mechanical ICT test is PF 0.81 before costs; padding the queue would only spend trials. 0 trials. Clone was on detached HEAD; checked out main; add_repo not available in this session. pytest 500 passed.
- 2026-12-28 R995: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: ICT Optimal Trade Entry; Fibonacci extension; ICT Power of Three / Judas swing -> EUR/USD (least-covered terms in the keyword check). Result: four new sources logged (Take Profit Trader's App OTE page; HKUST Fibonacci report; MQL5 blog 778873; Backtrex Judas swing page); no item added. Why: no source gives a fixed, measured, cost-inclusive EUR/USD edge with a holdout; the only mechanical Power-of-Three test (gold) is a coin flip; padding the queue would only spend trials. 0 trials. Clone was on detached HEAD; checked out main; add_repo not available in this session. pytest 500 passed.
- 2026-12-28 R996: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: Ross hook; three-bar reversal; Tillson T3 -> EUR/USD (least-covered terms in the keyword check). Result: five new sources logged (Oxfordstrat Ross hook test; FBS Ross hook page; Lingrid TradingView; HPotter 3-bar and T3 scripts); one page UNVERIFIED (paywall); no item added. Why: no source gives a fixed, measured, cost-inclusive EUR/USD edge with a holdout; the only quantified test is a full-sample parameter sweep on a futures portfolio with figures in images. 0 trials used.
- 2026-12-28 R997: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: kicker candlestick; Gann fan; Balance of Power -> EUR/USD (least-covered terms in the keyword check). Result: two new sources logged (TradesViz candlestick blog; MQL5 blog 781595); one page UNVERIFIED (bot check); no item added. Why: no source gives a fixed, measured, cost-inclusive EUR/USD edge with a holdout; the only EUR/USD figure is a grid EA single run, not a signal test. 0 trials. Clone was on detached HEAD; checked out main; add_repo not available in this session. pytest 500 passed.
- 2026-12-28 R998: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: hanging man candlestick; ICT order block; US bank-holiday thin liquidity -> EUR/USD (least-covered terms in the keyword check). Result: three new sources logged (algolego TradingView order-block placebo study; Dubuis DEV post; MQL5 blog 773687); no item added. Why: no source gives a fixed, measured, cost-inclusive EUR/USD edge with a holdout; the one placebo-controlled order-block test is negative on EURUSD; padding the queue would only spend trials. 0 trials. Clone was on detached HEAD; checked out main; add_repo not available in this session. pytest 500 passed.
- 2026-12-28 R999: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: belt hold candlestick; upside gap two crows / ladder bottom; EUR/USD December / turn-of-year -> EUR/USD (least-covered terms in the keyword check). Result: two new sources logged (BrokerXplorer belt-hold article; StoneX December seasonality note); no item added. Why: no source gives a fixed, measured, cost-inclusive EUR/USD edge with a holdout; belt-hold follow-through is ~50%; December seasonality is monthly with 6 dev Decembers, below the power floor and already closed. Padding the backlog with unsupported items would only add trials (CLAUDE.md rule 7).

- 2026-12-28 R1000: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: Ehlers Reflex; Elder Bull/Bear Power; separating lines / thrusting candlestick -> EUR/USD (zero-count terms in the keyword check). Result: one new source logged (TradingView qpFGRuYr), one re-opened (dfKRefJa), one UNVERIFIED (bot check); no item added. Why: no source gives a fixed, mechanical EUR/USD rule with costs and a holdout above the power floor; the families involved (Ehlers filters, candlesticks) already closed NONE. Observation for the human: R961-R1000 (40 consecutive refill passes) added no item; the refill line on indicator/candlestick keywords is exhausted.
- 2026-12-28 R1001: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: Herrick Payoff Index; Bollinger Wave PM; breakaway candlestick -> EUR/USD (zero-count terms). Result: two new sources logged (ProRealCode Wave PM, Myfxbook breakaway), no figures in either; no item added. Why: no fixed, cost-inclusive EUR/USD rule with a holdout; Herrick needs futures OI; candlestick family already NONE. Refill line remains exhausted (41 consecutive passes without an item). pytest 500 passed.
- 2026-12-28 R1002: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: tri-star candlestick; on-neck candlestick; central-bank "rate check" -> EUR/USD (least-covered terms in an ~80-term keyword check). Result: two new sources logged (Bulkowski TriStarBull and OnNeck pages, both near-random, no FX); no item added. Why: no fixed, cost-inclusive EUR/USD rule with a holdout; candlestick family already NONE; rate checks are a JPY event. Refill line remains exhausted (42 consecutive passes without an item). pytest 500 passed.

- 2026-12-28 R1003: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: matching low candlestick; Coppock curve; Wilder Directional Movement / ADX -> EUR/USD (least-covered terms in a ~46-term keyword check). Result: three new sources logged (zeta-zetra Matching Low, MQL5 blog 783296 grid Coppock EA, Vemtrac ADX page), none with a fixed cost-inclusive rule and holdout; no item added. Refill line remains exhausted (43 consecutive passes without an item). pytest 500 passed.

- 2026-12-28 R1004: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: three line strike candlestick; zero-lag MACD; point and figure -> EUR/USD (least-covered terms in a ~57-term keyword check). Result: two new sources logged (forexop Three Line Strike hit rates; MQL5 782962 MACD Sample audit, EURUSD H1 PF 0.90 after costs), one UNVERIFIED (bot check); no item added. Refill line remains exhausted (44 consecutive passes without an item). pytest 500 passed.

- 2026-12-28 R1005: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: crab harmonic pattern; quarter-end rebalancing flows; flags/pennants -> EUR/USD (least-covered terms in a ~140-term keyword check). Result: three new sources logged (Mruk crab page, satelysfx quarter-end post, Katsanos flags & pennants), none with a fixed cost-inclusive EUR/USD rule and holdout; no item added. Refill line remains exhausted (45 consecutive passes without an item). pytest 500 passed.

- 2026-12-28 R1006: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: hook reversal; island reversal; triple top -> EUR/USD (least-covered terms in a ~50-term keyword check). Result: four sources opened and logged, none with EUR/USD figures, costs and a holdout; no item added. Refill line remains exhausted (44 consecutive passes without an item). pytest 500 passed.
- 2026-12-28 R1007: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: diamond pattern; rounding bottom; Wyckoff spring/upthrust -> EUR/USD (least-covered terms in a ~90-term keyword check). Result: four sources opened and logged, none with EUR/USD figures, costs and a holdout (only mechanical holdout test, gold, is negative); no item added. Refill line remains exhausted (45 consecutive passes without an item). pytest 500 passed.
- 2026-12-28 R1008: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: weekend effect; turn of the month; dead cat bounce; shark harmonic; ATR volatility stop -> EUR/USD (least-covered terms in a ~80-term keyword check). Result: calendar hits all already logged; four new sources opened and logged, none with EUR/USD figures, costs and a holdout; no item added. Refill line remains exhausted (46 consecutive passes without an item). pytest 500 passed.
- 2026-12-29 R1009: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: Relative Volatility Index (Dorsey); WaveTrend oscillator; Gann Square of Nine -> EUR/USD (least-covered terms in a ~60-term keyword check). Result: three new sources opened and logged, none with EUR/USD figures, costs and a holdout; no item added. Refill line remains exhausted (47 consecutive passes without an item). Clone was on detached HEAD; checked out main. pytest 500 passed.
- 2026-12-29 R1010: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: supply and demand zones; Elder Force Index; Bill Williams Market Facilitation Index -> EUR/USD (least-covered terms in a ~100-term keyword check). Result: three new sources opened and logged (one cost-inclusive 28-pair zone study, negative), one UNVERIFIED (bot check); no item added. Refill line remains exhausted (48 consecutive passes without an item). pytest 500 passed.
- 2026-12-29 R1011: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: fakey (inside-bar false breakout); butterfly harmonic; head and shoulders -> EUR/USD (least-covered terms in a ~100-term keyword check). Result: three new sources opened and logged, none with EUR/USD figures, costs and a holdout; one UNVERIFIED (page failed to load); no item added. Refill line remains exhausted (49 consecutive passes without an item). Clone was on detached HEAD; checked out main. pytest 500 passed.
- 2026-12-29 R1012: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: identical three crows / three outside down; HalfTrend indicator; side-by-side white lines / downside gap -> EUR/USD (least-covered terms in a ~65-term keyword check). Result: two new sources opened and logged, none with EUR/USD figures, costs and a holdout; one UNVERIFIED (bot check); no item added. Refill line remains exhausted (50 consecutive passes without an item). Clone was on detached HEAD; checked out main. pytest 500 passed.
- 2026-12-29 R1013: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: Larry Williams Oops / smash day; bump and run reversal; three stars in the south / ladder top -> EUR/USD (least-covered terms in a ~60-term keyword check). Result: two new sources opened and logged, none with EUR/USD figures, costs and a holdout; one UNVERIFIED (bot check); no item added. Refill line remains exhausted (51 consecutive passes without an item). Clone was on detached HEAD; checked out main. pytest 500 passed.
- 2026-12-29 R1014: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: broadening formation / megaphone; counterattack lines; unique three river bottom -> EUR/USD (least-covered terms in a ~60-term keyword check). Result: three new sources opened and logged, none with EUR/USD figures, costs and a holdout; no item added. Refill line remains exhausted (52 consecutive passes without an item). Clone was on detached HEAD; checked out main. pytest 500 passed.
- 2026-12-29 R1015: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: ICT kill zones; advance block / deliberation candlestick; cypher harmonic -> EUR/USD (least-covered terms in a ~50-term keyword check). Result: four new sources opened and logged, none with EUR/USD figures, costs and a holdout; no item added. Refill line remains exhausted (53 consecutive passes without an item). Clone was on detached HEAD; checked out main.
- 2026-12-29 R1016: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: Connors Double Seven; ICT SMT divergence (EUR/USD vs GBP/USD / DXY); ICT break of structure / change of character -> EUR/USD (least-covered terms in a ~100-term keyword check). Result: four new sources opened and logged, none with EUR/USD figures, costs and a holdout; no item added. Refill line remains exhausted (54 consecutive passes without an item). Clone was on detached HEAD; checked out main. pytest 500 passed.
- 2026-12-29 R1017: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: Lorentzian classification / kernel regression; Ichimoku Chikou span; ICT midnight open -> EUR/USD (least-covered terms in a ~85-term keyword check). Result: three new sources opened and logged, none with EUR/USD figures, costs and a holdout (Chikou EA page reports its own post-2013 wipeout); no item added. Refill line remains exhausted (55 consecutive passes without an item). Clone was on detached HEAD; checked out main. pytest 500 passed.
- 2026-12-29 R1018: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: Weis wave; key / outside reversal day; Ehlers (Even Better) Sinewave -> EUR/USD (least-covered terms in a ~190-term keyword check). Result: three new sources opened and logged, none with EUR/USD figures, costs and a holdout; two further hits were already logged (R966, R972); no item added. Refill line remains exhausted (56 consecutive passes without an item). Clone was on detached HEAD; checked out main. pytest 500 passed.

- 2026-12-29 R1019: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: doji star; mat hold / rising three methods; inverted hammer -> EUR/USD (least-covered terms in a ~65-term keyword check). Result: three new sources opened and logged, none with EUR/USD figures, costs and a holdout; one Myfxbook hit redirected off-host and was not followed; no item added. Refill line remains exhausted (57 consecutive passes without an item). pytest 500 passed.
- 2026-12-29 R1020: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: evening star; spinning top; piercing line / dark cloud cover -> EUR/USD (least-covered terms in a ~40-term keyword check). Result: three new sources opened and logged, none with a signed, cost-inclusive EUR/USD effect and a holdout (Forexop spinning top EUR/USD daily +0.40% bullish vs -0.07% bearish is a watermark count with no dates, costs or holdout); the piercing/dark cloud search returned only an already-logged paper; no item added. Refill line remains exhausted (58 consecutive passes without an item). Clone was shallow and on detached HEAD; unshallowed and checked out main. pytest 500 passed.
- 2026-12-29 R1021: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: tower bottom / fry pan; morning doji star; high wave -> EUR/USD (least-covered terms in a ~45-term keyword check). Result: three new sources opened and logged, none with a signed, cost-inclusive EUR/USD effect and a holdout; no item added. Refill line remains exhausted (59 consecutive passes without an item). Clone was on detached HEAD; checked out main. pytest 500 passed.
- 2026-12-29 R1022: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: rising/falling window; ascending triangle / bull flag; Ichimoku kumo twist -> EUR/USD (least-covered terms in a ~105-term keyword check). Result: one new source opened and logged (ForexTester KumoBreakout, no usable figures or holdout); other searches returned only already-logged or promotional pages; no item added. Refill line remains exhausted (60 consecutive passes without an item). Clone was on detached HEAD; checked out main.
- 2026-12-29 R1023: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: Fibonacci pivot points; Connors Cumulative RSI; long-legged doji / rickshaw man -> EUR/USD (least-covered terms in a ~125-term keyword check). Result: three new sources opened and logged, none with a signed, cost-inclusive EUR/USD effect and a holdout; no item added. Refill line remains exhausted (61 consecutive passes without an item). Clone was on detached HEAD; checked out main. pytest 500 passed.
- 2026-12-29 R1024: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: DeMark pivot points; homing pigeon / harami cross; double bottom / falling wedge -> EUR/USD (least-covered terms in a ~110-term keyword check). Result: two new sources opened and logged, none with a signed, cost-inclusive EUR/USD effect and a holdout (Backtrex double top/bottom is AUD/USD, PF 1.00 after costs, no holdout); one Myfxbook hit redirected off-host and was not followed; no item added. Refill line remains exhausted (62 consecutive passes without an item). pytest 500 passed.
- 2026-12-29 R1025: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: on-neck / in-neck candlestick; symmetrical triangle breakout; rectangle range breakout -> EUR/USD (least-covered terms in a ~75-term keyword check: "In neck" 0, "Symmetrical triangle" 0, "On neck" 1, "Rectangle" 1). Result: one new source opened (Myfxbook in-neck table, empty), one page blocked by bot check, no source with a signed, cost-inclusive EUR/USD effect and a holdout; no item added. Refill line remains exhausted (63 consecutive passes without an item). Clone was on detached HEAD; checked out main. pytest 500 passed.
- 2026-12-29 R1026: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: meeting lines candlestick; cup and handle; separating lines / ladder bottom -> EUR/USD (least-covered terms in a ~80-term keyword check: "Meeting lines" 1, "Cup and handle" 2, "Separating lines" 4, "Ladder bottom" 4). Result: three sources opened and logged (MQL5 blog listing, LuxAlgo Bulkowski stock stats, empty Myfxbook table), none with a signed, cost-inclusive EUR/USD effect and a holdout; no item added. Refill line remains exhausted (64 consecutive passes without an item). Clone was on detached HEAD; checked out main. pytest 500 passed.
- 2026-12-29 R1027: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: rising wedge; linear regression channel; McGinley Dynamic -> EUR/USD (least-covered terms in a ~30-term keyword check: "Rising wedge" 0, "Linear regression channel" 2, "McGinley" 6). Result: three new sources opened and logged (strike.money stock stats, Loxx protected script, Quantum Algo guide), none with a signed, cost-inclusive EUR/USD effect and a holdout; no item added. Refill line remains exhausted (65 consecutive passes without an item). Clone was on detached HEAD; checked out main. pytest 500 passed.
- 2026-12-29 R1028: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: diamond top; zig zag; detrended price oscillator -> EUR/USD (least-covered terms in a ~75-term keyword check: "Diamond top" 0, "Zig zag" 1, "Detrended price" 3). Result: three new sources opened and logged (gogaz ZigZag stats script, MQL5 grid-DPO EA promotion, TradingView DPO script), none with a signed, cost-inclusive EUR/USD effect and a holdout; no item added. Refill line remains exhausted (66 consecutive passes without an item). Clone was on detached HEAD; checked out main. pytest 500 passed.
- 2026-12-29 R1029: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: Keltner channel; Renko; Schaff Trend Cycle -> EUR/USD (least-covered terms in a ~45-term keyword check: "Keltner" 3, "Renko" 3, "Schaff" 3). Result: three new sources opened and logged (MQL5 785861 Keltner-on-gold random-entry test, Trading Realism ES Renko reversal, MQL5 785999 grid STC EA promotion), none with a signed, cost-inclusive EUR/USD effect and a holdout; no item added. Refill line remains exhausted (67 consecutive passes without an item). Clone was on detached HEAD; checked out main. pytest 500 passed.
- 2026-12-29 R1030: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: pivot reversal; concealing baby swallow; Ultimate Oscillator -> EUR/USD (least-covered terms in a ~30-term keyword check: "Pivot reversal" 1, "Concealing baby" 1, "Ultimate oscillator" 3). Result: three new sources opened and logged (TradingView NkmqfEAK repainting study, TradingView fq8iiXQI script, Quantified Strategies UO paywalled post), none with a signed, cost-inclusive EUR/USD effect and a holdout; no item added. Refill line remains exhausted (68 consecutive passes without an item). Clone was on detached HEAD; checked out main. pytest 500 passed.
- 2026-12-29 R1031: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: inverse head and shoulders; triple bottom; Ichimoku Senkou span -> EUR/USD (least-covered terms in a ~55-term keyword check: "Inverse head" 0, "Triple bottom" 1, "Senkou" 1). Result: three sources opened and logged (TradingView WxdHwZF0 trade recap, Backtrex H&S on DAX, ThinkMarkets triple-bottom definition page) plus the already-logged ForexTester kumo page re-opened, none with a signed, cost-inclusive EUR/USD effect and a holdout; no item added. Refill line remains exhausted (69 consecutive passes without an item). Clone was on detached HEAD; checked out main. pytest 500 passed.
- 2026-12-29 R1032: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: rounding top; ABCD harmonic; TRIX -> EUR/USD (least-covered terms in a ~55-term keyword check: "Rounding top" 0, "ABCD" 2, "TRIX" 3). Result: four sources opened and logged (Bulkowski rounding tops, Take Profit Trader's App ABCD page, TradingView Alpha TRIX script, EA31337 gist), none with a signed, cost-inclusive EUR/USD effect and a holdout; no item added. Refill line remains exhausted (70 consecutive passes without an item). pytest 500 passed. No lead.
- 2026-12-30 R1033: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: Accumulation/Distribution; Fibonacci fan; WaveTrend -> EUR/USD (least-covered terms in a ~50-term keyword check: "Accumulation distribution" 0, "Fibonacci fan" 0, "Wave trend" 2). Result: two new sources opened and logged (TradingView AIkEE6mB Williams A/D script, TradingView MV9tTaED Fibonacci vs random ratios), WaveTrend hits all already logged; none with a signed, cost-inclusive EUR/USD effect and a holdout; no item added. Refill line remains exhausted (71 consecutive passes without an item). Clone was on detached HEAD; checked out main. pytest 500 passed. No lead.

- 2026-12-30 R1034: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: gravestone doji; Stochastic Momentum Index; three line break -> EUR/USD (least-covered terms in a ~50-term keyword check: "Gravestone" 4, "Stochastic momentum" 5, "Three line break" 5). Result: two new sources opened and logged (Liberated Stock Trader gravestone doji on Dow stocks, TradingView SMI stats listing), one page bot-blocked (UNVERIFIED, not used), three-line-break hits already logged; none with a signed, cost-inclusive EUR/USD effect and a holdout; no item added. Refill line remains exhausted (72 consecutive passes without an item). pytest 500 passed. No lead.

- 2026-12-30 R1035: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: measured move; price channel breakout; three drives -> EUR/USD (least-covered terms in a ~50-term keyword check: "Measured move" 0, "Price channel" 5, "Three drives" 6). Result: two new sources opened and logged (MQL5 786919 ORB 10-market holdout, MQL5 783965 grid Donchian EA), one page bot-blocked (UNVERIFIED, not used), three-drives hits already logged; none with a signed, cost-inclusive EUR/USD effect and a holdout; no item added. Refill line remains exhausted (73 consecutive passes without an item). pytest 500 passed. No lead.
- 2026-12-30 R1036: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: bat harmonic; crab harmonic; hanging man -> EUR/USD (least-covered terms in a ~60-term keyword check: "Bat pattern" 2, "Crab pattern" 2, "Hanging man" 4). Result: two new sources opened and logged (TradingView 6IDKt96R, Trendlyne 31610), one page bot-blocked (UNVERIFIED, not used), bat hits already logged; none with a signed, cost-inclusive EUR/USD effect and a holdout; no item added. Refill line remains exhausted (74 consecutive passes without an item). pytest 500 passed. No lead.
- 2026-12-30 R1037: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: takuri line; kicking candlestick; Sunday / weekend gap -> EUR/USD (least-covered terms in a ~65-term keyword check: "Takuri" 0, "Kicking" 1, "Sunday gap" 1). Result: three new sources opened and logged (thepatternsite Takuri line, Myfxbook kicking table, MQL5 781610 gold weekend gaps); none with a signed, cost-inclusive EUR/USD effect and a holdout; no item added. Refill line remains exhausted (75 consecutive passes without an item). pytest 500 passed. No lead.
- 2026-12-30 R1038: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: gap and go; turtle soup; Andrews pitchfork -> EUR/USD (least-covered terms in a ~27-term keyword check: "Gap and go" 0, "Turtle soup" 5, "Andrews pitchfork" 6). Result: three new sources opened and logged (cTrader 1129, MQL5 783576, EarnForex pitchfork guide), turtle-soup hits already logged; none with a signed, cost-inclusive EUR/USD effect and a holdout; no item added. Refill line remains exhausted (76 consecutive passes without an item). pytest 500 passed. No lead.
- 2026-12-30 R1039: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: z-score mean reversion; three black crows; abandoned baby -> EUR/USD (least-covered terms in a ~43-term keyword check: "Z-score" 4, "Three black crows" 5, "Abandoned baby" 7). Result: three new sources opened and logged (MQL5 article 24652, TradingView ymvBzYSw, Myfxbook three-black-crows table), abandoned-baby hits already logged or education pages; none with a signed, cost-inclusive EUR/USD effect and a holdout; no item added. Refill line remains exhausted (77 consecutive passes without an item). pytest 500 passed. No lead.
- 2026-12-30 R1040: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: on-neck; rising/falling three methods; deliberation candlestick -> EUR/USD (least-covered terms in a ~80-term keyword check: "On neck" 3, "Rising three" 5, "Deliberation" 6). Result: three sources opened and logged (Myfxbook on-neck table, Myfxbook three-methods table, TradingView V7zrJCBC); none with a signed, cost-inclusive EUR/USD effect and a holdout; no item added. Refill line remains exhausted (78 consecutive passes without an item). Clone was on detached HEAD; checked out main. pytest 500 passed. No lead.
- 2026-12-30 R1041: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: recent 2026 EUR/USD intraday papers; Aroon; Chande Kroll stop -> EUR/USD (keyword check: all ~56 candidate terms already covered). Result: one new source opened and logged (MQL5 787191, gold-only Aroon luck-control test); others already logged or education pages; none with a signed, cost-inclusive EUR/USD effect and a holdout; no item added. 0 trials used. No lead.
- 2026-12-30 R1042: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: upside gap two crows; Chaikin oscillator; Ehlers Center of Gravity -> EUR/USD (least-covered terms in a ~50-term keyword check: "Upside gap two crows" 3, "Center of gravity" 6, "Chaikin oscillator" 6). Result: two new sources opened and logged (MQL5 784950 Klinger grid EA, TradingView kxx2VH6l); others already logged or education pages; none with a signed, cost-inclusive EUR/USD effect and a holdout; no item added. pytest 500 passed. 0 trials used. No lead.
- 2026-12-30 R1043: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: polarized fractal efficiency; Twiggs money flow; thrusting line -> EUR/USD (least-covered terms in a ~33-term keyword check: "Polarized fractal" 6, "Twiggs" 6, "Thrusting" 7). Result: one new source opened and logged (MQL5 786044 EUR Switchback EA); others already logged or education pages; none with a signed, cost-inclusive EUR/USD effect and a holdout; no item added. pytest 500 passed. 0 trials used. No lead.
- 2026-12-30 R1044: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: MESA adaptive moving average; doji tri-star; three white soldiers -> EUR/USD (least-covered terms in a ~40-term keyword check: "Ehlers MESA" 1, "Tristar" 3, "Three white soldiers" 4). Result: three new sources opened and logged (MQL5 articles 23444 and 23038, Backtrex three-white-soldiers USD/JPY); tri-star hits already logged; none with a signed, cost-inclusive EUR/USD effect and a holdout; no item added. pytest 500 passed. 0 trials used. No lead.
- 2026-12-30 R1045: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: ladder top; Hikkake; stick sandwich -> EUR/USD (least-covered terms in a ~13-term keyword check: "Ladder top" 5, "Hikkake" 6, "Stick sandwich" 6). Result: two new sources opened and logged (Myfxbook Hikkake table, empty for EURUSD; EarnForex Hikkake blog, no statistics); others already logged or education pages; none with a signed, cost-inclusive EUR/USD effect and a holdout; no item added. pytest 500 passed. 0 trials used. No lead.
- 2026-12-30 R1046: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: identical three crows; matching low; tasuki gap -> EUR/USD (least-covered terms in a ~24-term keyword check, each 6 hits). Result: three new sources opened and logged (Myfxbook identical-three-crows and tasuki-gap tables, both empty for EURUSD; zeta-zetra matching-low page, no numeric results); none with a signed, cost-inclusive EUR/USD effect and a holdout; no item added (rule 3), 0 trials.
- 2026-12-30 R1047: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: shark harmonic; butterfly harmonic; pin bar -> EUR/USD (least-covered terms in a ~35-term keyword check: "Price action pin bar" 0, "Shark pattern" 3, "Butterfly harmonic" 5). Result: two new sources opened and logged (Liberated Stock Trader shark page, MQL5 787055 gold pin-bar random-entry test); butterfly hits already logged; none with a signed, cost-inclusive EUR/USD effect and a holdout; no item added (rule 3), 0 trials. pytest 500 passed. No lead.
- 2026-12-30 R1048: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: three-line strike; Hull moving average; Qstick -> EUR/USD (least-covered terms in a ~43-term keyword check: "Three-line strike" 1, "Hull moving average" 4, "Qstick" 7). Result: two new sources opened and logged (MQL5 784739 grid HMA EA, TradingView U5F49SlD Qstick script); three-line strike source already logged; none with a signed, cost-inclusive EUR/USD effect and a holdout; no item added (rule 3), 0 trials. Clone was on detached HEAD; checked out main. pytest 500 passed. No lead.
- 2026-12-30 R1049: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: bullish engulfing; Wolfe wave; belt hold -> EUR/USD (least-covered terms in a ~26-term keyword check: "Bullish engulfing" 1, "Wolfe wave" 6, "Belt hold" 7). Result: four new sources opened and logged (MQL5 785603 gold engulfing random-entry test, zeta-zetra EURUSD engulfing page, TradingView XlZ9xCNh, MQL5 768108 Wolfe dashboard); none with a signed, cost-inclusive EUR/USD effect and a holdout; no item added (rule 3), 0 trials. Clone was on detached HEAD; checked out main. pytest 500 passed. No lead.
- 2026-12-30 R1050: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: TTM squeeze; three inside up/down; Chande momentum oscillator -> EUR/USD (least-covered terms in a ~53-term keyword check: "TTM squeeze" 0, "Three inside" 5, "Chande momentum" 7). Result: three new sources opened and logged (TradingView 9pVJAc9l, Forexop three-inside page, MQL5 782799 grid CMO EA); none with a signed, cost-inclusive EUR/USD effect and a holdout; no item added (rule 3), 0 trials. Clone was on detached HEAD; checked out main. pytest 500 passed. No lead.
- 2026-12-30 R1051: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: rainbow MA/oscillator; random walk index; linear regression channel -> EUR/USD (least-covered terms in a ~31-term keyword check: "Rainbow" 7, "Random walk index" 8, "Linear regression channel" 8). Result: four new sources opened and logged (TradingView omhCMxeZ, MQL5 blog 785714, TradingView kXXnt5C5, MQL5 article 20347); none with a signed, cost-inclusive EUR/USD effect and a holdout; no item added (rule 3), 0 trials. Clone was on detached HEAD; checked out main. pytest 500 passed. No lead.
- 2026-12-30 R1052: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: negative volume index; STARC bands; Dorsey Inertia -> EUR/USD (least-covered terms in a ~15-term keyword check: "Negative volume" 5, "Stoller" 6, "Inertia" 6). Result: two new sources opened and logged (TradingView na7AA1eh, TradingView bzxmXFGd); NVI hits already logged or education pages; none with a signed, cost-inclusive EUR/USD effect and a holdout; no item added (rule 3), 0 trials. No lead.
- 2026-12-30 R1053: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: Kaufman efficiency ratio; price volume trend; Know Sure Thing -> EUR/USD (least-covered terms in a ~15-term keyword check: "Kaufman efficiency" 3, "Price volume trend" 7, "Know Sure Thing" 9). Result: three new sources opened and logged (MQL5 article 23310, MQL5 blog 785113, TradingView eAcgh1QK); none with a signed, cost-inclusive EUR/USD effect and a holdout; no item added (rule 3), 0 trials. No lead.
- 2026-12-30 R1054: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: morning star; squeeze momentum; marubozu -> EUR/USD (least-covered terms in a ~40-term keyword check: "Morning star" 6, "Squeeze momentum" 6, "Marubozu" 7). Result: three new sources opened and logged (The Next Trade morning star, Backtrex morning-star gold, TradingView Fckzv8iH); none with a signed, cost-inclusive EUR/USD effect and a holdout; no item added (rule 3), 0 trials. No lead.
- 2026-12-30 R1055: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: ALMA; bump and run; breakaway -> EUR/USD (least-covered terms in a ~68-term keyword check: "Arnaud" 3, "Bump and run" 5, "Breakaway" 6). Result: two new sources opened and logged (arXiv 2602.10785, Myfxbook breakaway), one UNVERIFIED (bot check); none with a signed, cost-inclusive EUR/USD effect and a holdout; no item added (rule 3), 0 trials. Clone was on detached HEAD; checked out main. pytest 500 passed. No lead.
- 2026-12-30 R1056: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: Vortex indicator; Williams %R; Coppock curve -> EUR/USD (least-covered terms in a ~30-term keyword check: "Vortex" 3, "Williams %R" 3, "Coppock" 4). Result: two new sources opened and logged (MQL5 blog 787033, Oxford Capital Strategies p=17449); none with a signed, cost-inclusive EUR/USD effect and a holdout; no item added (rule 3), 0 trials. Clone was on detached HEAD; checked out main. pytest 500 passed. No lead.
- 2026-12-31 R1057: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: Chaikin money flow; accumulation/distribution line; zero-lag moving average -> EUR/USD (least-covered terms in a ~75-term keyword check: "Chaikin money flow" 3, "Accumulation/distribution" 3, "Zero lag" 5). Result: three new sources opened and logged (MQL5 forum 478431, Oxford Capital Strategies p=16467, FXNX MA-crossover page); none with a signed, cost-inclusive EUR/USD effect and a holdout; no item added (rule 3), 0 trials. pytest 500 passed. No lead.
- 2026-12-31 R1058: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: dark cloud cover; kicker; Camarilla pivots -> EUR/USD (least-covered terms in a ~36-term keyword check: "Dark cloud" 8, "Kicker" 8, "Camarilla" 10). Result: three new sources opened and logged (zeta-zetra dark cloud cover, TradingView xn2FEQQj, TradingView MXkclJVM), one UNVERIFIED (bot check); none with a signed, cost-inclusive EUR/USD effect and a holdout; no item added (rule 3), 0 trials. pytest 500 passed.
- 2026-12-31 R1059: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: Bull Bear Power (Elder ray); piercing line; unique three river -> EUR/USD (least-covered terms in a ~35-term keyword check: "Bull Bear Power" 1, "Piercing" 8, "Unique three river" 8). Result: three new sources opened and logged (QuantifiedStrategies Elder ray, Myfxbook piercing, LiteFinance three rivers); none with a signed, cost-inclusive EUR/USD effect and a holdout; no item added (rule 3), 0 trials. pytest 500 passed.
- 2026-12-31 R1060: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: three outside up/down; WaveTrend; Ulcer index -> EUR/USD (least-covered terms in a ~15-term keyword check: "Wave trend" 4, "Three outside" 5, "Ulcer" 10). Result: two new sources opened and logged (FXOpen three outside, Backtrex MACD+RSI EUR/USD); none with a signed, cost-inclusive EUR/USD effect and a holdout; no item added, 0 trials.
- 2026-12-31 R1061: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: recent EUR/USD intraday papers; Keltner / Donchian breakout; Parabolic SAR; hourly seasonality -> EUR/USD. Result: five new sources opened and logged (dev.to howiprompt SAR, MQL5 785788, quantest-web Donchian, QuantConnect Keltner report, MQL5 786174 / 774527); none with a signed, cost-inclusive EUR/USD effect and a holdout clear of dev; no item added (rule 3), 0 trials. Clone was on detached HEAD; checked out main. pytest 500 passed. No lead.
- 2026-12-31 R1062: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: Gann HiLo activator; VIDYA; elastic volume weighted MA -> EUR/USD (least-covered terms: "Hilo activator" 0, "Elastic volume" 0, "VIDYA" 4). Result: two new sources opened and logged (MQL5 forextsd Profit Generator report, TradingView HCvuyx5x), one UNVERIFIED (bot check); none with a signed, cost-inclusive EUR/USD effect and a holdout; no item added (rule 3), 0 trials. pytest 500 passed. No lead.
- 2026-12-31 R1063: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: tower top; Elder force index; Awesome Oscillator -> EUR/USD (least-covered terms: "Tower top" 0, "Elder force" 8, "Awesome oscillator" 9). Result: three new sources opened and logged (Take Profit Trader's App AO, therighttrader tower top, FX Replay EFI); none with a signed, cost-inclusive EUR/USD effect and a holdout; no item added (rule 3), 0 trials. Clone was on detached HEAD; checked out main. pytest 500 passed. No lead.
- 2026-12-31 R1064: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: evening doji star; harami cross; Fibonacci retracement -> EUR/USD (least-covered terms: "Evening doji" 0, "Fibonacci retracement" 5, "Harami cross" 6). Result: three new sources opened and logged (thepatternsite evening doji star, zeta-zetra harami, Pineify Fibonacci); none with a signed, cost-inclusive EUR/USD effect and a holdout; no item added (rule 3), 0 trials. Clone was on detached HEAD; checked out main. pytest 500 passed. No lead.
- 2026-12-31 R1065: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: Pretty Good Oscillator; rising/falling three methods; shooting star -> EUR/USD (least-covered terms: "Pretty good oscillator" 4, "Rising three" 8, "Shooting star" 9). Result: three new sources opened and logged (MQL5 forum 113351, MQL5 blog 656896, TradingView gDgeByht); none with a signed, cost-inclusive EUR/USD effect and a holdout; no item added (rule 3), 0 trials. Clone was on detached HEAD; checked out main. pytest 500 passed. No lead.
- 2026-12-31 R1066: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: Ichimoku kumo twist; side-by-side white lines; meeting lines -> EUR/USD (least-covered terms: "Kumo twist" 4, "Side-by-side" 6, "Meeting lines" 7). Result: three new sources opened and logged (TradingView 9TckS6vn, Myfxbook side-by-side white lines, thepatternsite bullish meeting lines); none with a signed, cost-inclusive EUR/USD effect and a holdout; no item added (rule 3), 0 trials. Clone was on detached HEAD; checked out main. pytest 500 passed. No lead.
- 2026-12-31 R1067: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: triangular moving average; projection bands; ALMA -> EUR/USD (least-covered terms: "Triangular moving" 0, "Projection band" 1, "Arnaud Legoux" 4). Result: three new sources opened and logged (MQL5 blog 786662, LuxAlgo projection bands, TradingView u5R6y8cl); none with a signed, cost-inclusive EUR/USD effect and a holdout; no item added (rule 3), 0 trials. pytest 500 passed. No lead.
- 2026-12-31 R1068: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: three stars in the south; homing pigeon; Elder impulse -> EUR/USD (least-covered terms: "Three stars in the south" 7, "Homing pigeon" 9, "Elder impulse" 10). Result: three new sources opened and logged (MQL5 forextsd forum/87 report, capital.com homing pigeon, MQL5 blog 768826); none with a signed, cost-inclusive EUR/USD effect and a holdout; no item added (rule 3), 0 trials. Clone was on detached HEAD; checked out main. pytest 500 passed. No lead.
- 2026-12-31 R1069: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: disparity index; Connors RSI; mat hold -> EUR/USD (least-covered terms: "Disparity index" 7, "Connors RSI" 10, "Mat hold" 10). Result: three new sources opened and logged (MQL5 blog 771503, backtest.substack RSI(2), thepatternsite MatHold); none with a signed, cost-inclusive EUR/USD effect and a holdout; no item added (rule 3), 0 trials. Clone was on detached HEAD; checked out main. pytest 500 passed. No lead.
- 2026-12-31 R1070: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: HalfTrend; Intraday Momentum Index; shark harmonic pattern -> EUR/USD (least-covered terms: "Half trend" 3, "Intraday momentum index" 5, "Shark pattern" 6). Result: three new sources opened and logged (TradingView lL04fUNr, TradingView 3CufgHsc, QuantRocket business-day-forex-patterns); none with an untested signed, cost-inclusive EUR/USD effect and a holdout (QuantRocket is a variant of closed B14/E017); no item added, 0 trials. Clone was on detached HEAD; checked out main. pytest 500 passed. No lead.
- 2026-12-31 R1071: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: FRAMA; Guppy multiple moving average; standard error bands -> EUR/USD (least-covered terms: "Fractal adaptive" 3, "Guppy" 3, "Standard error band" 3). Result: three new sources opened and logged (MQL5 blog 780804, mechanicalforex p=570, NautilusTrader fx_mean_reversion_ax); none with a signed, cost-inclusive EUR/USD effect and a holdout; no item added (rule 3), 0 trials. Clone was on detached HEAD; checked out main. pytest 500 passed. No lead.
- 2026-12-31 R1072: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: ADXR; three-line break; standard deviation channel -> EUR/USD (least-covered terms: "ADXR" 0, "Three-line break" 0, "Standard deviation channel" 0). Result: three new sources opened and logged (TradingView aL9WWfRz, MQL5 blog 786878, TradingView 6JnvLw3j); three-line break hits already logged; none with a signed, cost-inclusive EUR/USD effect and a holdout; no item added (rule 3), 0 trials. pytest 500 passed. No lead.
- 2026-12-31 R1073: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: SSL channel; TD Combo; Woodies CCI -> EUR/USD (least-covered terms: "SSL channel" 0, "TD Combo" 0, "Woodies CCI" 0). Result: three new sources opened and logged (TradingView Z0JJ4Zpb, TradingView Kza8NTja, DailyFX 2014 CCI backtest); TD Combo hits already logged; none with a signed, cost-inclusive EUR/USD effect and a holdout; no item added (rule 3), 0 trials. Clone was on detached HEAD; checked out main. pytest 500 passed. No lead.
- 2026-12-31 R1074: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: 1-2-3 reversal; LSMA; Ehlers cyber cycle -> EUR/USD (least-covered terms: "1-2-3 pattern" 0, "LSMA" 3, "Cyber cycle" 5). Result: three new sources opened and logged (StrategyQuant 1-2-3 blog, forextsd EA LSMA v1.2 report, QuantConnect VAAMACrossFX); cyber cycle hits already logged; none with a signed, cost-inclusive EUR/USD effect and a holdout; no item added (rule 3), 0 trials. pytest 500 passed. No lead.
- 2026-12-31 R1075: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: butterfly harmonic pattern; Fibonacci pivot; Gann HiLo activator -> EUR/USD (least-covered terms: "Butterfly pattern" 1, "Fibonacci pivot" 5, "Gann HiLo" 8). Result: one new source opened and logged (forexop Fibonacci retracement study, a pooled null without trades or costs); other hits already logged or without statistics; none with a signed, cost-inclusive EUR/USD effect and a holdout; no item added (rule 3), 0 trials. pytest 500 passed. No lead.
- 2026-12-31 R1076: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: Elder Thermometer; Chande TrendScore; Ehlers Elegant Oscillator -> EUR/USD (least-covered terms: "Thermometer" 0, "Trend score" 0, "Elegant oscillator" 0). Result: three new sources opened and logged (fxcodebase Elder Thermometer, Tradingpedia TrendScore, TradingView pppgminz); none with results, let alone a signed, cost-inclusive EUR/USD effect with a holdout; no item added (rule 3), 0 trials. pytest 500 passed. No lead.
- 2026-12-31 R1077: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: displaced moving average; percentage price oscillator; speed resistance lines -> EUR/USD (least-covered terms: all 0). Result: two new sources opened and logged (MQL5 785522 grid PPO EA, LuxAlgo speed resistance lines); DMA hits without statistics; none with a signed, cost-inclusive EUR/USD effect and a holdout; no item added (rule 3), 0 trials. pytest 500 passed. No lead.
- 2026-12-31 R1078: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: Wilder volatility system; Bollinger %b; psychological line -> EUR/USD (least-covered terms: "Volatility system" 0, "Bollinger %b" 4, "Psychological line" 7). Result: two new sources opened and logged (TradingView YReIYYzc, abouttrading substack PSY); %b hits without statistics; none with a signed, cost-inclusive EUR/USD effect and a holdout; no item added (rule 3), 0 trials. Clone was on detached HEAD; checked out main. pytest 500 passed. No lead.
- 2026-12-31 R1079: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: Ehlers Trend Vigor; moving average envelope; Coral Trend -> EUR/USD (least-covered terms: "Trend vigor" 0, "Moving average envelope" 1, "Coral trend" 5). Result: three new sources opened and logged (R-bloggers Trend Vigor IV, MQL5 777080, TradingView kc6Itas8); none with a signed, cost-inclusive EUR/USD effect and a holdout; no item added (rule 3), 0 trials. Clone was on detached HEAD; checked out main. pytest 500 passed. No lead.
- 2026-12-31 R1080: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: Savitzky-Golay filter; Kirshenbaum bands; Ehlers Rocket RSI -> EUR/USD (least-covered terms: "Savitzky" 0, "Kirshenbaum" 1, "Rocket RSI" 1). Result: two new sources opened and logged (MQL5 article 24393, TASC Traders' Tips 2018/05); Kirshenbaum search returned only Bollinger material; none with a signed, cost-inclusive EUR/USD effect and a holdout; no item added (rule 3), 0 trials. Clone was on detached HEAD; checked out main. pytest 500 passed. No lead.
- 2027-01-01 R1081: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: Price Zone Oscillator; Ehlers Decycler; Accelerator Oscillator -> EUR/USD (least-covered terms: "Price zone oscillator" 0, "Decycler" 5, "Accelerator oscillator" 6). Result: three new sources opened and logged (thinkorswim PriceZoneOscillatorLX, TradingView yPiJgjyR, MQL5 787329); none with a signed, cost-inclusive EUR/USD effect and a holdout; no item added (rule 3), 0 trials. Clone was on detached HEAD; checked out main. pytest 500 passed. No lead.
- 2027-01-01 R1082: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: Williams fractal breakout; Vertical Horizontal Filter; True Strength Index -> EUR/USD (least-covered terms: "Bill Williams fractal" 0, "True Strength" 2, "VHF" 2). Result: two new sources opened and logged (MQL5 article 23575, MQL5 blog 787008); VHF search returned only already-logged sources. No item meets the bar (fixed signed rule, EUR/USD-testable, independent holdout evidence); none added. 0 trials used.
- 2027-01-01 R1083: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: Kase Permission Stochastic; Rahul Mohindar Oscillator; smoothed Heikin Ashi -> EUR/USD (least-covered terms: "Kase permission" 0, "Smoothed heikin" 0, "Mohindar" 1). Result: four new sources opened and logged (TradingView xpxIXQLT, Trading Tuitions RMO, TradingView Is0LQdiz, MQL5 786555); none with a signed, cost-inclusive EUR/USD effect and a holdout; no item added (rule 3), 0 trials. Clone was on detached HEAD; checked out main. pytest 500 passed. No lead.
- 2027-01-01 R1084: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: Ehlers roofing filter; Ehlers Instantaneous Trendline; Stiffness indicator -> EUR/USD (least-covered terms: "Ehlers Roofing" 1, "Instantaneous Trend" 5, "Stiffness" 6), plus one generic roofing-filter search. Result: four new sources opened and logged (TradingView JwQlZ3wu, TradingView MSH4KJ4x, thinkorswim StiffnessStrat, MQL5 787291); none with a signed, cost-inclusive positive EUR/USD effect and a holdout (MQL5 787291 is negative for EUR/USD); no item added (rule 3), 0 trials. Clone was on detached HEAD; checked out main. pytest 500 passed. A durable data copy is still needed before 2027-02-05. No lead.
- 2027-01-01 R1085: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: Chande Forecast Oscillator; WaveTrend oscillator; Jurik moving average -> EUR/USD (least-covered terms: "Forecast oscillator" 5, "Wave trend" 6, "Jurik" 7). Result: four new sources opened and logged (TradingView UzWNaJp8, TradingView JBkhGG04, MQL5 article 20488, forextsd arttrader15 report); none gives a fixed, signed, cost-inclusive EUR/USD effect with a holdout, so no item added. 0 trials used.
- 2027-01-01 R1086: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: Ehlers Voss predictive filter; Ehlers Universal Oscillator; Market Meanness Index -> EUR/USD (least-covered terms, 0 hits each). Result: four new sources opened and logged (TradingView CymW3DRi, thinkorswim UniversalOscillatorStrat, TradingView idea tKAOrxs6, MQL5 article 22911); none gives a fixed, signed, cost-inclusive EUR/USD effect with a holdout, so no item added. 0 trials used. pytest 500 passed. No lead.
- 2027-01-01 R1087: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Indicator terms saturated, so angles were calendar/macro: January/turn-of-year seasonality; flash PMI direction; recent out-of-sample EUR/USD predictability papers. Result: three new sources opened and logged (MNI January seasonality, Nasdaq/DailyFX January effect, TradingView 51CV8Rgy); monthly seasonality is too underpowered on dev (~6 observations) and PMI direction needs the blocked consensus calendar; no item added (rule 3), 0 trials. Clone was on detached HEAD; checked out main. pytest 500 passed. No lead.
- 2027-01-01 R1088: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: weekend gap / Sunday open; US holiday half-days and year-end thin markets; pre-holiday effect -> EUR/USD (least-covered calendar terms: "Monday gap" 1, "half-day" 5, "Sunday open" 5, "pre-holiday" 8). Result: three new sources opened and logged (Harbourfront Quant weekend-gap summary, TradingView ZEMZiNCk, FXStreet year-end Chicago PMI note); none gives a fixed, signed, cost-inclusive EUR/USD effect with a holdout, so no item added (rule 3), 0 trials. pytest 500 passed. No lead.
- 2027-01-01 R1089: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: Fed H.4.1 weekly release; US Treasury auction tails; ECB weekly financial statement -> EUR/USD (least-covered central-bank/funding terms). Result: three new sources opened and logged (EBC and forex.com Treasury-auction explainers, Wikipedia H.4.1); none gives a fixed, signed, cost-inclusive EUR/USD effect with a holdout, so no item added (rule 3), 0 trials. R601 notice and R775/R867 decisions still open; not resent. pytest 500 passed. No lead.
- 2027-01-01 R1090: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: retail sentiment contrarian; gold lead-lag; US 10-year yield lead-lag -> EUR/USD (least-covered cross-asset terms, 1 hit each). Result: three new sources opened and logged (DailyFX SSI page, rahulsp-research cross-asset lead-lag, CXO dollar-euro/stocks/gold); none gives a fixed, signed, cost-inclusive EUR/USD effect with a holdout, so no item added (rule 3), 0 trials. pytest 500 passed. No lead.
- 2027-01-01 R1091: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: Frankfurt/European-open hour direction; EUR/USD intraday variance ratio; first-half-hour -> last-half-hour intraday momentum (least-covered terms: "first half-hour" 2, "Frankfurt open" 3, "variance ratio" 3). Result: three new sources opened and logged (MQL5 article 24572, Mechanical Forex p=5263, Jin et al. Hull 3303156); none gives a fixed, signed, cost-inclusive EUR/USD effect with a holdout, and two overlap already-tested ideas (E009 hour profile; E027/E038 intraday momentum), so no item added (rule 3), 0 trials. No lead.
- 2027-01-01 R1092: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: EUR/USD option-expiry (10:00 NY cut) pinning; quarter-end rebalancing; Hurst-exponent regime filter (least-covered terms: "Hurst" 4, "option expir" 4, "quarter-end" 4). Result: four new sources opened and logged (curupira-blog Hurst, MQL5 article 24480, TradingView Ge1aDt2n, investingLive expiry list); none gives a fixed, signed, cost-inclusive EUR/USD effect with a holdout, so no item added (rule 3), 0 trials. Clone was on detached HEAD; checked out main. pytest 500 passed. No lead.
- 2027-01-01 R1093: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: ECB inter-meeting speeches; EUR/USD order-flow imbalance; 25-delta risk reversals (least-covered terms: "ECB speak" 1, "tick imbalance" 2, "option skew" 4). Result: four new sources opened and logged (ECB blog 2026-09-24, Fed IFDP 830r, Della Corte et al. 2012, FXStreet 2018 RR note); the only net-of-cost OOS result (Della Corte et al.) is pooled across nine pairs on proprietary UBS flow, so no item added (rule 3), 0 trials. Clone was on detached HEAD; checked out main. pytest 500 passed. No lead.
- 2027-01-01 R1094: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: EUR/CHF -> EUR/USD lead-lag; BTP-Bund spread -> EUR/USD; 17:00 NY rollover behaviour (least-covered terms: "EURCHF" 1, "swap rate" 1, "BTP" 4). Result: three new sources opened and logged (MQL5 article 25237, FXStreet 2026-12-28 rollover spreads, FXStreet/ING 2023-09-29); none gives a signed, cost-inclusive EUR/USD effect with a holdout on obtainable data -> no item added. 0 trials.
- 2027-01-01 R1095: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: euro-area (TARGET2) holidays with US open; FX settlement/value-date effects; UK bank holidays (least-covered terms: "value date" 1, "Target2 holiday" 0, "bank holiday" 3). Result: three sources opened and logged (FXStreet 2014-04-21, IMF WP 2026/156, babypips 2015-08-31); none gives a signed, cost-inclusive EUR/USD effect with a holdout, and holiday sessions are too few for the 1-pip bar -> no item added. 0 trials. Clone was on detached HEAD; checked out main. pytest 500 passed. A durable data copy is still needed before 2027-02-05.
- 2027-01-01 R1096: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: euro-area bank stocks (SX7E) -> EUR/USD; German preliminary CPI reaction; GBP/USD -> EUR/USD lead-lag (least-covered terms: "Stoxx banks" 1, "cable" 5, "German CPI" 7). Result: four sources opened and logged (forex.com 2018-06-07, XTB 2019-11-28, FXStreet 2020-01-13, Cai & Zhang EFM 2016 abstract); none gives a signed, cost-inclusive EUR/USD effect with a holdout -> no item added. 0 trials. Clone was on detached HEAD; checked out main. pytest 500 passed. A durable data copy is still needed before 2027-02-05.
- 2027-01-01 R1097: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: US weekly jobless claims; Ifo release; DST transition weeks -> EUR/USD (keyword counts saturated, all >= 4). Result: three sources opened and logged (XTB 2026-01-08, FXStreet 2026-01-26, Durham/Nower 2024-10 news page); none gives a signed, cost-inclusive EUR/USD effect with a holdout -> no item added. 0 trials. Clone was on detached HEAD; checked out main. pytest 500 passed. A durable data copy is still needed before 2027-02-05. No lead.
- 2027-01-01 R1098: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: macro-announcement-day premium in FX; EUR/USD time-series momentum net of costs; overnight vs intraday decomposition (least-covered terms: "Savor" 0, "night effect" 1, "Moskowitz" 3). Result: three sources opened and logged (Du NAU WP, Ai/Bansal/Guo NBER 31923, Fortuin 2022 thesis); none gives a signed, cost-inclusive EUR/USD effect with a holdout -> no item added. 0 trials. Clone was on detached HEAD; checked out main. pytest 500 passed. A durable data copy is still needed before 2027-02-05. No lead.
- 2027-01-01 R1099: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: EUR/USD volatility risk premium; PBOC USD/CNY fixing -> EUR/USD; Kalman-filter trend following (keyword counts saturated; least covered "volatility risk premium" 3, "Kalman" 4, "CNH" 4). Result: three sources opened and logged (MQL5 article 24567, TradingView nd8EpyQ5, ING/FXStreet 2024-03-25); none gives a signed, cost-inclusive EUR/USD effect with a holdout (closest: MQL5 24567, EUR/USD PF 0.89, negative). No item added; no lead.
- 2027-01-01 R1100: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: ECB monetary policy accounts release; Fed Chair semiannual testimony; EU-Bond syndication days -> EUR/USD (least-covered terms: "EU-Bond" 0, "ECB minutes" 1, "Fed Chair testimony" 1). Result: three sources opened and logged (VoxEU column on CEPR DP 21606, Admiral Markets 2026, XTB 2024-03-06); Commission syndication page failed to load. None gives a signed, cost-inclusive EUR/USD effect with a holdout -> no item added. 0 trials. Clone was on detached HEAD; checked out main. pytest 500 passed. A durable data copy is still needed before 2027-02-05. No lead.
- 2027-01-01 R1101: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: CFTC positioning extremes; Juneteenth US holiday; ISM manufacturing release -> EUR/USD (least-covered terms: "Juneteenth" 3, "CFTC" 4, "ISM" 4). Result: three sources opened and logged (FXStreet 2026-12-07 CFTC study, FXStreet 2018-09-03 ISM, XTB 2026-06-19); none gives a signed, cost-inclusive EUR/USD effect with a holdout -> no item added. 0 trials. Clone was on detached HEAD; checked out main. pytest 500 passed. R601 notice not resent; durable data copy still needed before 2027-02-05. No lead.
- 2027-01-01 R1102: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: FOMC blackout / pre-announcement drift; dot-plot (SEP) FOMC meetings; NFP surprises/revisions -> EUR/USD (least-covered terms: "NFP revision" 2, "Fed blackout" 3, "dot plot" 8). Result: three sources opened and logged (Liberty Street 2018-11, XTB 2026-12-09, FXStreet 2021-09-02); none gives a signed, cost-inclusive EUR/USD effect with a holdout -> no item added. 0 trials. Clone was on detached HEAD; checked out main. pytest 500 passed. Durable data copy still needed before 2027-02-05. No lead.
- 2027-01-01 R1103: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: EUR/USD Monday/day-of-week effect; European Council summits; German Bund auctions (plus Thanksgiving week) -> EUR/USD (least-covered terms: "Monday effect" 3, "Black Friday" 3, "EU summit" 4, "Bund auction" 4). Result: sources opened and logged (Seasonax day-of-week page, Bush & Stephens IDEAS page re-checked, Saxo 2020-04-24, FXStreet 2018-11-19; MarketPulse link dead); none gives a signed, cost-inclusive EUR/USD effect with a holdout -> no item added. 0 trials. Clone was on detached HEAD; checked out main. pytest 500 passed. Durable data copy still needed before 2027-02-05. No lead.
- 2027-01-01 R1104: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: month-end Treasury index extension -> USD; FX order-book round-number clustering; Italian election event risk -> EUR/USD (least-covered terms: "index extension" 1, "OANDA order book" 1, "Italian election" 4). Result: three sources opened and logged (NY Fed Liberty Street 2024-09, arXiv 1307.5440, CME Group 2018-02-26); none gives a signed, cost-inclusive EUR/USD effect with a holdout -> no item added. 0 trials. Clone was on detached HEAD; checked out main. pytest 500 passed. Durable data copy still needed before 2027-02-05. No lead.
- 2027-01-02 R1105: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: lunar cycles; SNB policy announcements; quad witching -> EUR/USD (least-covered terms: "full moon" 2, "Swiss National Bank" 2, "quad witching" 2). Result: three sources opened and logged (MQL5 19530, SNB QB 2020/1, babypips 2026-12-18); none gives a signed, cost-inclusive EUR/USD effect with a holdout -> no item added. 0 trials. Clone was on detached HEAD; checked out main. pytest 500 passed. Durable data copy still needed before 2027-02-05. No lead.
- 2027-01-02 R1106: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: April/May dividend-season USD seasonality; ECB Sintra forum; Diwali flows -> EUR/USD (least-covered terms: "ex-dividend" 1, "Diwali" 3, "Sintra" 3-4). Result: two sources opened and logged (investingLive/SocGen 2024-04-03, FXStreet/ING 2025-07-02); Diwali hits INR-only, not opened; none gives a signed, cost-inclusive EUR/USD effect with a holdout -> no item added. 0 trials. Clone was on detached HEAD; checked out main. pytest 500 passed. Durable data copy still needed before 2027-02-05. No lead.
- 2027-01-02 R1107: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: US TIC capital flows; US advance GDP surprise; Philly Fed manufacturing -> EUR/USD (least-covered terms: "Treasury International Capital" 5, "GDP advance" 8, "Philly Fed" 12). Result: three sources opened and logged (FRED FORTREASNET16713, Dukascopy 2021-10-28, FXStreet 2023-08-17); none gives a signed, cost-inclusive EUR/USD effect with a holdout -> no item added. 0 trials. Clone was on detached HEAD; checked out main. pytest 500 passed. Durable data copy still needed before 2027-02-05. No lead.
- 2027-01-02 R1108: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: BoE MPC announcements; US government shutdowns; Fed stress-test results release -> EUR/USD (least-covered terms: "Super Thursday" 0, "government shutdown" 3, "stress test" 3). Result: three sources opened and logged (BoE SWP 1,050, FXStreet 2025-10-02, Fed press release 2025-06-27); none gives a signed, cost-inclusive EUR/USD effect with a holdout -> no item added. 0 trials. pytest 500 passed. Durable data copy still needed before 2027-02-05. No lead.
- 2027-01-02 R1109: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: German factory orders; UoM consumer sentiment; December/year-end USD seasonality (cross-currency basis, G-SIB) -> EUR/USD (least-covered terms: "year-end basis" 0, "euro-area PMI" 1, "German factory orders" 3). Result: three sources opened and logged (FXStreet 2019-09-05, FXStreet 2018-07-12, CME Group 2026-11-25); none gives a signed, cost-inclusive EUR/USD effect with a holdout -> no item added. 0 trials. Clone was on detached HEAD; checked out main. pytest 500 passed. Durable data copy still needed before 2027-02-05. No lead.
- 2027-01-02 R1110: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: US core PCE release; ECB bank lending survey release; US debt-ceiling episodes -> EUR/USD (least-covered terms: "core PCE" 0, "ECB bank lending survey" 6, "debt ceiling" 11). Result: three sources opened and logged (FXStreet 2026-12-22, ECB press release 2026-10-27, ING THINK 2023-05-10); none gives a signed, cost-inclusive EUR/USD effect with a holdout -> no item added. 0 trials. Clone was on detached HEAD; checked out main. pytest 500 passed. Durable data copy still needed before 2027-02-05. No lead.
- 2027-01-02 R1111: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: Eurostat flash GDP; French/Spanish preliminary CPI; EIA weekly crude inventories -> EUR/USD (least-covered terms: "crude oil inventor" 1, "Eurostat GDP" 3, "French CPI" 3). Result: three sources opened and logged (FXStreet 2019-01-31, XTB 2025-06-27, FXStreet 2019-07-24); none gives a signed, cost-inclusive EUR/USD effect with a holdout -> no item added. 0 trials. Clone was on detached HEAD; checked out main. pytest 500 passed. Durable data copy still needed before 2027-02-05. No lead.
- 2027-01-02 R1112: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: lagged US real yield change; lagged 2-year US-German spread change; US breakeven change -> EUR/USD (least-covered terms: "real yield" 0, "2-year yield differential" 0, "breakeven" 5). Result: four sources opened and logged (Volmageddon 2026-04-06, FXCM 2023-06-27, Macquarie WP 16-07, same Volmageddon for breakevens); none gives a signed, cost-inclusive lagged EUR/USD effect with a holdout -> no item added. 0 trials.
- 2027-01-02 R1113: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: China trade balance; US Treasury quarterly refunding; lagged copper return -> EUR/USD (least-covered terms: "Chinese trade" 1, "US Treasury refunding" 1, "copper" 5). Result: three sources opened and logged (FXStreet 2019-01-14, MarketPulse 2023-11-01, UCD Cosmos copper page); none gives a fixed, signed, cost-inclusive EUR/USD effect with a holdout -> no item added. pytest 500 passed. No lead.
- 2027-01-02 R1114: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: euro-area unemployment release; Chicago Fed National Activity Index; euro-area monthly current account -> EUR/USD (least-covered terms: "Chicago Fed National" 2, "euro-area unemployment" 9, "current account" 11). Result: three sources opened and logged (XTB 2025-09-01, FXStreet 2022-09-26, ECB BoP press release 2025-10-20); none gives a fixed, signed, cost-inclusive EUR/USD effect with a holdout -> no item added. 0 trials. Clone was on detached HEAD; checked out main. pytest 500 passed. Durable data copy still needed before 2027-02-05. No lead.
- 2027-01-02 R1115: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: German trade balance; euro-area retail sales; US housing starts -> EUR/USD (least-covered terms: "German trade balance" 0, "euro-area retail" 0, "US housing starts" 7). Result: three sources opened and logged (XTB 2026-03-10, XTB 2025-12-04, XTB 2021-08-18); none gives a fixed, signed, cost-inclusive EUR/USD effect with a holdout -> no item added. 0 trials. Clone was on detached HEAD; checked out main. pytest 500 passed. Durable data copy still needed before 2027-02-05. No lead.
- 2027-01-02 R1116: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: Sentix investor confidence; euro-area M3 money supply; US durable goods orders -> EUR/USD (keyword check saturated; all candidate terms at 4 files: "Sentix", "M3", "durable goods"). Result: three sources opened and logged (FXStreet 2026-08-10, Continuum Economics 2024-01-26, FXStreet 2022-05-25); none gives a fixed, signed, cost-inclusive EUR/USD effect with a holdout -> no item added. 0 trials. Clone was on detached HEAD; checked out main. pytest 500 passed. Durable data copy still needed before 2027-02-05. No lead.
- 2027-01-02 R1117: Actions idle (last run 51903571367, recorded as E055); no backlog item ready -> refill pass (protocol step 4). Angles: Italian preliminary CPI; euro-area PPI; US import prices -> EUR/USD (least-covered terms: "Italian CPI" 1, "euro-area PPI" 1, "import prices" 2). Result: three sources opened and logged (FXStreet/ING 2025-10-31, XTB 2025-09-03, FXStreet 2019-06-13); none gives a fixed, signed, cost-inclusive EUR/USD effect with a holdout -> no item added. 0 trials. pytest 500 passed. Durable data copy still needed before 2027-02-05. No lead.
