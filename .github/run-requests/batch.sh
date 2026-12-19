# Research batch queue. Edit and push this file to run the commands below on GitHub Actions
# (workflow: .github/workflows/research-batch.yml). Run from repo root, data already ingested.
# Only pre-registered experiments may be queued here. Never queue --block oos without a written dev/val conclusion.
# Request: 2026-12-19 R856 E054 (B67) FRAMA (N = 131) daily trend rule: sign(16:00 NY close - FRAMA), held 16:00 NY D -> 16:00 NY D+1,
# test dates 2016-01-01..2020-12-31, DEV block only, 1 trial, block-20 bootstrap, p < 0.05, mean > 1 pip.
# Pre-registered in experiments/2026-12-19_E054_frama/. No val, no OOS.
set -euo pipefail
mkdir -p backtests/validation_reports
python scripts/run_e054_frama.py | tee backtests/validation_reports/E054_results.txt
