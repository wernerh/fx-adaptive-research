# E055 Conclusion (2026-12-26, R943)

## Decision: **NONE on dev** (pre-registered rule, applied exactly). **Not a LEAD.**
Rule (`bollinger_squeeze.decide_b68`): < 300 trades -> NONE; SIGNAL if mean signed > 1.0 pip AND date-cluster bootstrap 95% CI lower > 0
AND one-sided t p < 0.05; WEAK if mean > 0 and (CI lower > 0 or p < 0.05); else NONE.
- B68: n 656 (>= 300); mean +2.112 pips/trade is above 1.0, but CI (-1.752, 6.029) includes 0 and p 0.1442 >= 0.05 -> neither SIGNAL
  nor WEAK -> **NONE**.
- LEAD condition 1 fails (no SIGNAL). Net stays positive at SPEC 4 (+1.503) and x1.5 (+1.198), but that does not count without SIGNAL.
  No notification.

## Reading the result (cautions, no new numbers)
- The point estimate has the published sign and is larger than the author's tuning figure, but the trade returns are very dispersed
  (3R target, 2 ATR stop) and 656 trades cannot tell a mean of about 2 pips from zero. An effect of this size is not excluded; it is
  not shown either.
- The year pattern (two strong years, four near zero or negative) and the long-leg figure are descriptive. They are not reasons to
  test one leg, a year filter or other parameters.
- The no-squeeze-gate variant is also not significant (p 0.0761) and is descriptive only; it must not become a new item chosen on
  this result.
- The test statistic does not adjust for the 274 registered trials.

## Next
B68 closed NONE (rejected_hypotheses.md); B68v closed unearned (0 trials), because only SIGNAL earns val. No dev re-test with other band,
percentile, window, stop, target, time exit, gate removal, single leg or the fade sign. Trials dev 265, val 9, total 274. Next run:
backlog refill.
