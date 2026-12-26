# Research batch queue. Edit and push this file to run the commands below on GitHub Actions
# (workflow: .github/workflows/research-batch.yml). Run from repo root, data already ingested.
# Only pre-registered experiments may be queued here. Never queue --block oos without a written dev/val conclusion.
# Request: 2026-12-26 R942 E055 (B68) H1 Bollinger squeeze breakout: BB(20, 2.0), squeeze = width <= 10th pct of 120 bars within 6 bars,
# 2 x ATR(14) stop, 3R target, 48 H1-bar time exit, entries 2015-02-01..2020-12-31, DEV block only, 1 trial, date-cluster bootstrap,
# p < 0.05, mean > 1 pip. Pre-registered in experiments/2026-12-26_E055_bollinger_squeeze/. No val, no OOS.
set -euo pipefail
mkdir -p backtests/validation_reports
python scripts/run_e055_bollinger_squeeze.py | tee backtests/validation_reports/E055_results.txt
