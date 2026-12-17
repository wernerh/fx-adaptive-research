# E053 Conclusion (2026-12-17, R813)

## Decision: **WEAK on dev** (pre-registered rule, applied exactly). **Not a LEAD.**
Rule (`directional_change.decide_b66`): >= 300 trades (16,594); SIGNAL if mean signed > 1.0 pip AND cluster-bootstrap 95% CI lower > 0 AND
one-sided t p < 0.05; WEAK if mean > 0 and (CI lower > 0 or p < 0.05), but not SIGNAL; else NONE.
- B66: mean +0.605 pips, CI (0.404, 0.797), t 5.578 -> statistically positive, but the mean is below the 1-pip bar, and so is the whole CI
  -> not SIGNAL -> **WEAK**.
- LEAD condition 1 fails (no SIGNAL). Condition 3 fails as well: costs x1.5 give -0.163 pips per trade. No notification.

## Reading the result (cautions, no new numbers)
- The gross effect is statistically clear on dev: both legs and every calendar year have a positive mean. It is too small to trade: SPEC 4
  costs leave +0.093 pips per trade and x1.5 turns it negative. The SPEC 4 net total is close to its own maximum drawdown.
- Here the binding constraint is cost, not sample size; the opposite of E052.
- The high hit rate and median are produced by the exit rule, as fixed in the methodology, and are not evidence of an edge.
- The OSV entry filter adds little over entering at the confirmation (descriptive).
- Trades spanning a weekend lost on average. Dropping them now would be a post-hoc subset, and the remaining mean is still below 1 pip.
- One possible reading is short-run mean reversion in mid quotes. The mechanism was not tested here.
- The test statistic does not adjust for the 272 registered trials.

## Next
B66 closed WEAK (rejected_hypotheses.md); B66v closed unearned (0 trials), because only SIGNAL earns val. No dev re-test with other
thresholds, OSV levels, exits, one leg, weekend exclusion or the trend sign. Trials dev 263, val 9, total 272. Next run: backlog refill.
