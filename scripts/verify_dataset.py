"""Check a restored data/processed/eurusd_m1.parquet against the recorded data quality report.

Used when the dataset comes from the stored workflow artifact instead of a fresh download. Every figure in the recorded
report must match exactly, so experiments keep running on the same bars. Any difference exits non-zero.

    python scripts/verify_dataset.py [--expected <quality report json>]
"""
import argparse
import json
import sys
from pathlib import Path

from _common import PROCESSED, ROOT, load_bars
from fxresearch.data import quality_report

EXPECTED = ROOT / "backtests" / "validation_reports" / "data_quality_2015-01-01_2026-10-30.json"


def differences(actual: dict, expected: dict) -> dict:
    """Keys of the computed report that are absent from, or differ from, the recorded one -> (actual, expected)."""
    return {k: (v, expected.get(k)) for k, v in actual.items() if k not in expected or expected[k] != v}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--expected", default=str(EXPECTED))
    args = ap.parse_args()
    actual = quality_report(load_bars())
    bad = differences(actual, json.loads(Path(args.expected).read_text()))
    print(json.dumps(actual, indent=2))
    if bad:
        print(f"MISMATCH {PROCESSED.name} vs {Path(args.expected).name} (actual, expected): {bad}")
        return 1
    print("dataset matches the recorded quality report")
    return 0


if __name__ == "__main__":
    sys.exit(main())
