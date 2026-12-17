import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import verify_dataset  # noqa: E402
from fxresearch.data import quality_report, synthetic_bars  # noqa: E402


def _run(monkeypatch, tmp_path, bars, expected):
    p = tmp_path / "q.json"
    p.write_text(json.dumps(expected))
    monkeypatch.setattr(verify_dataset, "load_bars", lambda: bars)
    monkeypatch.setattr(sys, "argv", ["verify_dataset.py", "--expected", str(p)])
    return verify_dataset.main()


def test_matching_dataset_passes_and_extra_recorded_keys_are_ignored(monkeypatch, tmp_path):
    bars = synthetic_bars(end="2024-01-10")
    assert _run(monkeypatch, tmp_path, bars, {**quality_report(bars), "source": "x", "files": {}}) == 0


def test_missing_bar_or_missing_key_fails(monkeypatch, tmp_path):
    bars = synthetic_bars(end="2024-01-10")
    q = quality_report(bars)
    assert _run(monkeypatch, tmp_path, bars.drop(bars.index[500]), q) == 1
    del q["bars"]
    assert _run(monkeypatch, tmp_path, bars, q) == 1


def test_recorded_report_has_every_checked_key():
    recorded = json.loads(verify_dataset.EXPECTED.read_text())
    assert set(quality_report(synthetic_bars(end="2024-01-10"))) <= set(recorded)
