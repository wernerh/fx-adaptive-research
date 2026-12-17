# Research batch queue. Edit and push this file to run the commands below on GitHub Actions
# (workflow: .github/workflows/research-batch.yml). Run from repo root, data already ingested.
# Only pre-registered experiments may be queued here. Never queue --block oos without a written dev/val conclusion.
# Request: 2026-12-17 R811 E053 (B66) directional-change 0.1% overshoot fade (long OSV <= -0.31 in a downtrend, short OSV >= +0.10 in an
# uptrend), exit at the opposite confirmation, entries 2015-08-01..2020-12-31, DEV block only, 1 trial, date-cluster bootstrap,
# p < 0.05, mean > 1 pip, >= 300 trades. Pre-registered in experiments/2026-12-17_E053_dc_overshoot/. No val, no OOS.
# Re-queued 2026-12-17 R812: run 50139002963 failed at the data download, before E053 ran (no result seen). Same command, unchanged.
set -euo pipefail
mkdir -p backtests/validation_reports
python scripts/run_e053_dc_overshoot.py | tee backtests/validation_reports/E053_results.txt
