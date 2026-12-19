"""R855: can look-ahead accounting alone reproduce Gurrib & Elshareif (2016) FRAMA on EUR/USD? Synthetic only.

No market data, no trial. Driftless Gaussian random walk, 4,034 weekdays (2000-01-04..2015-06-25), annual vol 11.3%
(the paper's risk figure), 24 intraday steps for high/low. FRAMA per the paper: alpha = exp(-4.6 (D - 1)), N = 131
(halves 65 older + 66 recent days), position = sign(close - FRAMA). Two accountings:
  causal    position at close t earns the return t -> t+1
  same_day  position at close t is credited with the return t-1 -> t (look-ahead)
"""
import json
from pathlib import Path

import numpy as np

N_DAYS, N_PATHS, STEPS, VOL, N, W = 4034, 200, 24, 0.113, 131, -4.6
PAPER = {"annual_return_pct": 24.53, "annual_risk_pct": 11.32, "trades": 583}


def frama_position(high, low, close, n=N):
    """Sign of close - FRAMA; uses bars up to and including t only."""
    half = n // 2
    f = close[0]
    pos = np.zeros(len(close))
    for t in range(1, len(close)):
        if t >= n - 1:
            a, m = t - n + 1, t - n + 1 + half
            h1 = (high[a:m].max() - low[a:m].min()) / half
            h2 = (high[m:t + 1].max() - low[m:t + 1].min()) / (n - half)
            h = (high[a:t + 1].max() - low[a:t + 1].min()) / n
            d = np.log2((h1 + h2) / h)
            alpha = float(np.clip(np.exp(W * (d - 1)), 0.01, 1.0))
            f += alpha * (close[t] - f)
            pos[t] = np.sign(close[t] - f) or pos[t - 1]
        else:
            f += 0.01 * (close[t] - f)
    return pos


def main():
    rng = np.random.default_rng(0)
    rows = {"causal": [], "same_day": [], "trades": []}
    for _ in range(N_PATHS):
        x = np.cumsum(rng.normal(0, VOL / np.sqrt(260 * STEPS), N_DAYS * STEPS)).reshape(N_DAYS, STEPS)
        px = np.exp(x)
        close = px[:, -1]
        p = frama_position(px.max(1), px.min(1), close)
        r = np.diff(np.log(close))
        rows["causal"].append(260 * 100 * np.mean(p[:-1] * r))
        rows["same_day"].append(260 * 100 * np.mean(p[1:] * r))
        q = p[N - 1:]
        rows["trades"].append(int((np.diff(q) != 0).sum()))
    out = {"paper": PAPER, "n_paths": N_PATHS, "n_days": N_DAYS, "vol": VOL, "N": N, "seed": 0, "market_data": False, "n_trials": 0}
    for k, v in rows.items():
        out[k] = {"mean": round(float(np.mean(v)), 2), "p2.5": round(float(np.quantile(v, .025)), 2),
                  "p97.5": round(float(np.quantile(v, .975)), 2)}
    dest = Path(__file__).resolve().parents[1] / "backtests/validation_reports/R855_frama_lookahead_synthetic.json"
    dest.write_text(json.dumps(out, indent=2) + "\n")
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
