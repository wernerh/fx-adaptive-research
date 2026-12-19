# E054 Hypothesis: FRAMA (N = 131) daily trend rule on EUR/USD (B67), dev only (pre-registered 2026-12-19 R856, before any run)

- **H1 (B67):** on dev test dates from the first trading date of 2016 to the end of 2020, holding EUR/USD long (short) from 16:00 NY on D
  to 16:00 NY on the next trading date when the 16:00 NY close of D is above (below) its fractal adaptive moving average earns a mean
  signed mid return > 1 pip per day.
- **H0:** the mean daily signed return is zero.
- **Origin [PUB, weak]:** Gurrib & Elshareif, IJEF 8(2), 2016, doi:10.5539/ijef.v8n2p171 (opened R855; entry in
  research/academic_studies.md). Daily EUR/USD 2000-01-04 to 2015-06-25, N = 131 chosen in-sample: 24.53%/yr at 11.32% risk.
- **Mechanism (story):** trend following whose smoothing speeds up when the price path is smooth. Sign fixed: trend.
- **Parent experiment / variable changed:** none (new family: fractal-dimension adaptive average). Hold, return definition and decision
  rule follow E019/E050/E051 (B16 rule, 16:00 NY daily hold); the new variable is the signal.
- **Contamination note:** daily 16:00 NY dev returns were used by E019, E037, E041, E042, E050, E051, E052. The closest relative, E019
  (12-month momentum), was NONE. No FRAMA statistic has been computed on market data in this repo. Dev usable.
- **Prior expectation:** low. N was picked on the evaluation sample; no out-of-sample test, significance test or spread model; the
  paper does not say whether the signal day's own return is credited.
- **Power:** the published size is roughly 10 pips/day; E050 on the same dates had SD 50.2 pips and CI (-3.478, 1.441). A NONE rejects
  the published size, not an effect of 1-2 pips/day. 273 registered trials after this one (lesson R092).
- **Why now:** only `ready` backlog item (B67, added R855); last research-batch run 50150494725 (E053) recorded R813; nothing queued
  or in progress.
