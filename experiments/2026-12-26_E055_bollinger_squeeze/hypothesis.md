# E055 Hypothesis: Bollinger-band squeeze breakout, H1 EUR/USD (B68), dev only (pre-registered 2026-12-26 R942, before any run)

- **H1 (B68):** on the dev block, entering in the direction of an H1 close outside BB(20, 2.0) within 6 bars after a squeeze (band
  width <= its 10th percentile over the last 120 H1 bars), with a 2 x ATR(14) stop, a 3R target and a 48 H1-bar time exit, earns a
  mean signed mid return > 1 pip per trade (entries 2015-02-01..2020-12-31).
- **H0:** the mean signed return per trade is zero.
- **Sign fixed now:** breakout (trend-following). The fade sign is not tested.
- **Origin [PUB, weak]:** Al-murad, MQL5 blog 785107, 2026-12-16 (logged in research/academic_studies.md, R941). EURUSD as reported:
  tuning 2021-02..2024-11 about +0.3 pips/trade (468 trades), holdout 2024-12..2026-12 about +2.7 pips/trade (197 trades), spread
  included, no commission/slippage, no significance test.
- **Mechanism (reading, not verified):** volatility clustering; order flow released after a quiet spell.
- **Parent experiment / variable changed:** none (new family: volatility-contraction gate on a band breakout). Entry fill, roll and
  spread exclusions, statistics and decision rule from E045/E047-E049/E053. Closest relatives: E004 (Asian-range breakout, NONE), E048
  (1h swing-level break-and-retest, NONE); the new variable vs E048 is the squeeze gate.
- **Contamination note:** no Bollinger statistic has been computed on market data in this repo. Dev 2015-2020 lies entirely before the
  author's data (2021-2026), so this is a clean test of the author's fixed rule. Dev usable.
- **Prior expectation:** low. Vendor source; the tuning-period edge (+0.3 pips) is below SPEC 4 costs; breakout relatives failed here.
  274 registered trials including this one, so a single p just under 0.05 is expected noise; hence the separate B68v val confirmation.
- **Why now:** only `ready` backlog item; last research-batch run 50511687954 (E054) recorded; nothing queued or in progress.
