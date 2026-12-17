"""R814 feasibility arithmetic, NOT an experiment: turnover of the Gradojevic-Gencay (2013) 1-minute moving-average rules.

Uses a driftless Gaussian random walk only (no market data, no trial). Each sign flip closes one position and opens the
opposite one, i.e. one round trip. Cost per round trip = mean gross minus mean SPEC 4 net from the recorded E053 result.
"""
import json
from pathlib import Path

import numpy as np

PAIRS = [(1, 50), (1, 200), (5, 200), (2, 200), (1, 150)]
BARS_PER_DAY, DAYS, SEED = 1440, 1000, 0
E053_GROSS_PIPS, E053_SPEC4_NET_PIPS = 0.605, 0.093  # experiments/registry, E053 (R813)
OUT = Path(__file__).resolve().parents[1] / "backtests/validation_reports/R814_ma_crossover_turnover_synthetic.json"


def flips_per_day(path: np.ndarray, short: int, long: int) -> float:
    c = np.concatenate([[0.0], np.cumsum(path)])
    ma_long = (c[long:] - c[:-long]) / long
    ma_short = ((c[short:] - c[:-short]) / short)[long - short:]
    s = ma_short - ma_long >= 0
    return float(np.count_nonzero(s[1:] != s[:-1]) / (len(s) / BARS_PER_DAY))


def main() -> None:
    path = np.cumsum(np.random.default_rng(SEED).normal(size=BARS_PER_DAY * DAYS))
    flips = {f"{a},{b}": round(flips_per_day(path, a, b), 2) for a, b in PAIRS}
    cost = E053_GROSS_PIPS - E053_SPEC4_NET_PIPS
    res = {
        "what": "synthetic random-walk turnover, no market data, not a trial",
        "seed": SEED, "days": DAYS, "flips_per_day": flips,
        "mean_flips_per_day": round(float(np.mean(list(flips.values()))), 2),
        "spec4_cost_pips_per_round_trip_from_E053": round(cost, 3),
        "spec4_cost_pips_per_day": {k: round(v * cost, 2) for k, v in flips.items()},
        "mean_spec4_cost_pips_per_day": round(float(np.mean(list(flips.values()))) * cost, 2),
        "x1_5_cost_pips_per_day": round(
            float(np.mean(list(flips.values()))) * (E053_GROSS_PIPS + 0.163), 2),
        "paper_pure_ma_mean_daily_return_1e-4": round(float(np.mean(
            [6.07, 5.61, 4.39, 0.99, 4.82, 4.47, 0.91, 4.27, 5.79, 4.37])), 3),
    }
    OUT.write_text(json.dumps(res, indent=2) + "\n")
    print(json.dumps(res, indent=2))


if __name__ == "__main__":
    main()
