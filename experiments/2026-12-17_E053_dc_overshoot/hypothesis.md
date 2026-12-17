# E053 Hypothesis: directional-change overshoot fade, 0.1% threshold (B66), dev only (pre-registered 2026-12-17 R811, before any run)

- **H1 (B66):** on the dev block, after a 0.1% directional change (DC) in EUR/USD 1-minute mid closes is confirmed and price overshoots
  further (OSV <= -0.31 in a downtrend, >= +0.10 in an uptrend), fading the overshoot until the next opposite 0.1% confirmation earns a
  mean signed mid return > 1 pip per trade (entries 2015-08-01..2020-12-31).
- **H0:** the mean signed return per trade is zero.
- **Sign fixed now:** contrarian (long in a downtrend's overshoot, short in an uptrend's overshoot).
- **Origin [PUB, weak]:** Bakhach, Tsang, Ng & Chinthalapati, "Backlash Algorithm" (link and details in research/academic_studies.md, added
  R810): EUR/USD, applied Jan-Jul 2015, gross of costs, no EUR/USD significance test. Ye et al. (same file) use the opposite, trend-following
  entry, so the sign is not settled in the literature.
- **Mechanism (reading, not verified):** liquidity provision against short-run order-flow pressure.
- **Parent experiment / variable changed:** none (new family: event-time directional-change signal with an event-based exit). Entry-fill,
  roll and spread exclusions, statistics and decision rule are those of E045/E047-E049.
- **Contamination note:** related families already tested on dev: post-jump reversal (E043, NONE), daily reversal (E021), round-number and
  pivot touches (E018/E045/E047, NONE), momentum families (E024-E027, E049). None used DC events. No DC statistic has been computed on
  EUR/USD data in this repo. Dev usable.
- **Prior expectation:** low. The paper's gross total is about 0.94 bp per trade (backlog B66, simple division), i.e. right at the 1-pip bar,
  and SPEC 4 costs would take a large part of it. 272 registered trials after this one, so a single p just under 0.05 is expected noise;
  hence the separate B66v val confirmation.
- **Why now:** only `ready` backlog item; last research-batch run 44712462069 (E052) recorded; nothing queued or in progress.
