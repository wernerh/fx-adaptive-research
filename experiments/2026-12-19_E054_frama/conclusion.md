# E054 Conclusion (2026-12-19, R857)

## Decision: **NONE on dev** (pre-registered rule, applied exactly). **Not a LEAD.**
Rule (`tsmom.decide_b16`): SIGNAL if mean daily signed return > 1.0 pip AND block-20 bootstrap 95% CI lower > 0 AND one-sided t p < 0.05;
WEAK if mean > 0 and (CI lower > 0 or p < 0.05); else NONE.
- B67: mean -0.568 pips/day, CI (-3.235, 2.191), p 0.6577 -> the mean is not positive -> **NONE**.
- LEAD condition 1 fails (no SIGNAL). Condition 3 fails as well: net is negative at SPEC 4 and at costs x1.5. No notification.

## Reading the result (cautions, no new numbers)
- The published size, roughly 10 pips/day by the backlog power note, lies far above the CI. It did not carry over to 2016-2020, the years
  after the paper's sample. An effect of 1-2 pips/day is not excluded.
- This does not show why the paper's figure is high. In-sample choice of N and the timing of the credited return both remain open.
- Costs are not the binding constraint: the rule trades rarely and loses before costs.
- The long/short split and the year pattern are descriptive. They are not reasons to test one leg or the contrarian sign.
- The test statistic does not adjust for the 273 registered trials.

## Next
B67 closed NONE (rejected_hypotheses.md); B67v closed unearned (0 trials), because only SIGNAL earns val. No dev re-test with other N, W,
split, bar close, single leg or the contrarian sign. Trials dev 264, val 9, total 273. Next run: backlog refill.
