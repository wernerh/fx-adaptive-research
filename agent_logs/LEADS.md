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


### 2026-12-16 R775: update to the R601 notice (new option, not a new notification)
- Option (3) now has a concrete candidate for **B12/E015 (NFP continuation)**: the public dataset
  [ZipLime/us-economic-events](https://huggingface.co/datasets/ZipLime/us-economic-events) (official US release times, 2010+, no key).
  Only its description page was read; the data are unchecked. It has no consensus values, so B6 stays blocked.
- Decision needed (human): approve or refuse this third-party source for B12, given that BLS refused our runner (R024).

### 2026-12-20 R867: update to the R601 notice (deadline, not a new notification)
- The batch workflow now restores price data from the GitHub artifact `eurusd-m1-parquet`, which **expires 2027-02-05**. Dukascopy refused
  a fresh download from the runner (HTTP 403, R812). After expiry, new experiments may have no data source.
- Decision needed (human): choose a durable place for a data copy before 2027-02-05 (only matters if the project continues).
