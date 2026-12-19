"""E054 (backlog B67): fractal adaptive moving average (FRAMA, N = 131), daily EUR/USD, 16:00 NY hold, dev only.

Definitions (fixed in pre-registration, R856, before any run):
* Daily quotes: `tsmom.daily_quotes` (16:00 NY bid/ask open per trading date). A date is VALID if that quote exists.
* Close C(D) = mid of that quote. High H(D) / low L(D) = max mid high / min mid low of the 1-minute bars opening in
  [16:00 NY previous valid date, 16:00 NY D); for the first valid date, all bars of the block before 16:00 NY D.
* FRAMA on valid dates only. Window = the N = 131 valid dates ending at D: older part 65 dates, recent part 66.
  h1, h2, h = (highest high - lowest low) / number of dates, for older part, recent part and full window.
  Dim = log2((h1 + h2) / h) (h = 0 -> Dim = 1); alpha = exp(-4.6 (Dim - 1)) clipped to [0.01, 1].
  Seed: F = C on the 131st valid date. Afterwards F = F_prev + alpha (C - F_prev).
* Signal s(D) = sign(C(D) - F(D)), evaluated as sign((1 - alpha)(C(D) - F_prev)), which is the same quantity without
  rounding noise at alpha = 1. Exactly 0 -> previous s (0 until the first non-zero value; that happens in warm-up).
* Test dates: trading dates >= `test_start` with a next trading date. Excluded and counted, first failing check in this
  order: `no_next`, `missing_now`, `missing_next`, `no_signal` (not seeded, or s still 0).
* Signed return = s(D) x (mid16(D+1) - mid16(D)) in pips, D+1 = next trading date. Never the return ending at D.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from .data import PIP
from .sessions import NY

N = 131
N_OLD = 65
W = -4.6
ALPHA_MIN, ALPHA_MAX = 0.01, 1.0
CLOSE_HOUR = 16


def daily_hlc(bars: pd.DataFrame, q: pd.DataFrame) -> pd.DataFrame:
    """Mid high / low / close per valid trading date of `q` (index: trading date)."""
    c = (q["bid"] + q["ask"]) / 2
    c = c[c.notna()]
    bounds = pd.DatetimeIndex([pd.Timestamp(d.year, d.month, d.day, CLOSE_HOUR, tz=NY) for d in c.index]).tz_convert("UTC")
    # bar k belongs to valid date j when bounds[j-1] <= open < bounds[j]
    j = np.searchsorted(bounds.as_unit("ns").asi8, bars.index.as_unit("ns").asi8, side="right")
    hi = ((bars["bid_high"] + bars["ask_high"]) / 2).groupby(j).max()
    lo = ((bars["bid_low"] + bars["ask_low"]) / 2).groupby(j).min()
    pos = np.arange(len(c))
    return pd.DataFrame({"high": hi.reindex(pos).to_numpy(), "low": lo.reindex(pos).to_numpy(), "close": c.to_numpy()},
                        index=c.index)


def frama(hlc: pd.DataFrame, n: int = N, n_old: int = N_OLD) -> pd.DataFrame:
    """Filter state and signal per valid date. Row D uses rows up to D only. Rows before the seed are NaN / signal 0."""
    h, lo, c = (hlc[k].to_numpy(dtype=float) for k in ("high", "low", "close"))
    m = len(c)
    f, dim, alpha, sig = np.full(m, np.nan), np.full(m, np.nan), np.full(m, np.nan), np.zeros(m)
    if m >= n:
        f[n - 1] = c[n - 1]
    for t in range(n, m):
        a, b = t - n + 1, t - n + 1 + n_old
        r1 = (np.nanmax(h[a:b]) - np.nanmin(lo[a:b])) / n_old
        r2 = (np.nanmax(h[b:t + 1]) - np.nanmin(lo[b:t + 1])) / (n - n_old)
        r = (np.nanmax(h[a:t + 1]) - np.nanmin(lo[a:t + 1])) / n
        dim[t] = np.log2((r1 + r2) / r) if r > 0 else 1.0
        alpha[t] = float(np.clip(np.exp(W * (dim[t] - 1)), ALPHA_MIN, ALPHA_MAX))
        gap = c[t] - f[t - 1]
        f[t] = f[t - 1] + alpha[t] * gap
        s = float(np.sign((1 - alpha[t]) * gap))
        sig[t] = s if s != 0 else sig[t - 1]
    return pd.DataFrame({"close": c, "frama": f, "dim": dim, "alpha": alpha, "signal": sig}, index=hlc.index)


def build_daily(q: pd.DataFrame, fr: pd.DataFrame, test_start) -> tuple[pd.DataFrame, dict]:
    """One row per test date (columns compatible with `tsmom.cost_summary`) and the exclusion counts."""
    bid, ask = q["bid"].to_numpy(dtype=float), q["ask"].to_numpy(dtype=float)
    mid = (bid + ask) / 2
    dates = list(q.index)
    skips = {"no_next": 0, "missing_now": 0, "missing_next": 0, "no_signal": 0}
    rows = []
    for i, d in enumerate(dates):
        if d < test_start:
            continue
        if i + 1 >= len(dates):
            skips["no_next"] += 1
            continue
        if np.isnan(mid[i]):
            skips["missing_now"] += 1
            continue
        if np.isnan(mid[i + 1]):
            skips["missing_next"] += 1
            continue
        r = fr.loc[d]
        if r["signal"] == 0:
            skips["no_signal"] += 1
            continue
        ret = (mid[i + 1] - mid[i]) / PIP
        rows.append({"pos": i, "date": d, "next_date": dates[i + 1], "signal": float(r["signal"]), "ret_pips": ret,
                     "signed_pips": r["signal"] * ret, "entry_spread_pips": (ask[i] - bid[i]) / PIP,
                     "exit_spread_pips": (ask[i + 1] - bid[i + 1]) / PIP, "dim": r["dim"], "alpha": r["alpha"],
                     "gap_pips": (r["close"] - r["frama"]) / PIP})
    cols = ["pos", "date", "next_date", "signal", "ret_pips", "signed_pips", "entry_spread_pips", "exit_spread_pips",
            "dim", "alpha", "gap_pips"]
    return pd.DataFrame(rows, columns=cols), skips
