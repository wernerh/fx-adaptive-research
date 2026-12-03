# Leads

Results that meet the LEAD definition in docs/AUTONOMOUS_PROTOCOL.md. Each entry needs a human decision
(usually: approve a one-time OOS evaluation). Newest first.

_No leads yet._

## Pipeline notices

### 2026-12-03 R601: PIPELINE BLOCKED (research queue stalled), sent once; do not resend
- No research-batch run since 44712462069 (2026-11-20, E052). Since then ~290 hourly refill passes (R308-R601) have added
  no admissible backlog item. Recent angles are micro-currency pegs and minor central banks with near-zero expected yield.
- Data download and the workflow are fine; the blocker is the admission rule (verified signed, lagged EUR/USD evidence plus
  the R090 power floor), which the literature no longer satisfies.
- Status: 52 experiments, 271 registered trials, no lead. Parked items B7/B8 need fresh (OOS) data; B6 is blocked on an
  economic-calendar source.
- Decision needed (human): (1) pause or slow the hourly schedule; (2) change refill admission rules (SPEC section 11 first);
  (3) supply new data (e.g. calendar with consensus for B6); or (4) approve OOS use for a parked item; or (5) close the project line.

