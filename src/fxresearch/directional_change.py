"""E053 (backlog B66): directional-change (DC) overshoot fade, 0.1% threshold, EUR/USD, dev only.

Definitions (fixed in the backlog, R810, and pre-registered 2026-12-17 R811, before any run). Prices are mid closes in exact
integer units of 2 x mid x 1e5 (close = bid_close + ask_close, as E018/E045-E049), so every threshold test is integer arithmetic.

* State machine, theta = 0.001, over all 1-minute closes in time order (weekend gaps are not reset):
  uptrend: track the highest close Pmax; a downturn is confirmed at the first close <= Pmax x (1 - theta);
  downtrend: track the lowest close Pmin; an upturn is confirmed at the first close >= Pmin x (1 + theta).
  Before the first confirmation both extremes are tracked; the first confirmation sets the initial direction.
* PDCC = Pmax x (1 - theta) in the downtrend that follows, Pmin x (1 + theta) in the uptrend. OSV = ((close - PDCC) / PDCC) / theta.
* Signal: long at the first close in a downtrend with OSV <= -0.31; short at the first close in an uptrend with OSV >= +0.10. The
  confirmation bar counts. At most one signal per trend (a skipped signal is not replaced).
* Entry: open of the first bar at or after signal bar + 1 min (<= + 5 min). Exit: open of the first bar at or after the opposite
  confirmation bar + 1 min (no delay limit). No stop, target or time limit.
* Skips, counted under the first failing check: `coverage` (no entry bar within 5 min), `reversed` (opposite confirmation bar is
  before the entry bar), `no_exit` (trend or exit fill not finished by the end of the bars), `roll` (entry NY time in
  [16:30, 18:30)), `spread` (entry spread > 2.0 pips), `overlap` (entry before the previous trade's exit).
* Cluster = NY trading date (17:00 roll) of the entry. Decision = `post_jump.decide_b48` (E045/E047-E049 thresholds).

The signal uses closes up to the signal bar only; the exit uses closes up to the confirmation bar only.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from .data import PIP
from .post_jump import decide_b48, evaluate
from .round_numbers import _SCALE, _fill, _in_roll, MAX_ENTRY_SPREAD_PIPS
from .sessions import trading_date

MIN_EVENTS = 300
THETA = 0.001
OSV_LONG = -0.31
OSV_SHORT = 0.10
# Exact integer forms: close vs extreme x (1 -/+ theta), and close vs PDCC x (1 + OSV x theta).
_TH = 1_000                      # 1 / theta
_OS = 100_000                    # 1 + OSV x theta in units of 1e-5
_LONG_NUM = 99_969               # 1 - 0.31 x 0.001
_SHORT_NUM = 100_010             # 1 + 0.10 x 0.001

_TREND_COLS = ["trend", "conf_i", "ext_u", "signal_i", "end_i"]
_TRADE_COLS = ["signal_ts", "entry_ts", "exit_ts", "trading_date", "direction", "ret_pips", "signed_pips", "net_bidask_pips",
               "entry_spread_pips", "exit_spread_pips", "hold_min", "spans_weekend"]


def close_units(bars: pd.DataFrame) -> np.ndarray:
    return np.rint((bars["bid_close"].to_numpy() + bars["ask_close"].to_numpy()) * _SCALE).astype(np.int64)


def find_trends(c: np.ndarray) -> pd.DataFrame:
    """One row per confirmed trend: trend (+1 up / -1 down), conf_i (confirmation bar), ext_u (the extreme that the confirmation
    was measured from), signal_i (first close meeting the OSV level, -1 if none), end_i (opposite confirmation bar, -1 if open)."""
    rows: list[list[int]] = []
    trend, cur = 0, None
    hi = lo = None
    for i, x in enumerate(np.asarray(c, dtype=np.int64).tolist()):
        if hi is None:
            hi = lo = x
            continue
        new = 0
        if trend >= 0:
            if x > hi:
                hi = x
            elif x * _TH <= hi * (_TH - 1):
                new = -1
        if trend <= 0 and new == 0:
            if x < lo:
                lo = x
            elif x * _TH >= lo * (_TH + 1):
                new = 1
        if new:
            if cur is not None:
                cur[4] = i
            cur = [new, i, hi if new < 0 else lo, -1, -1]
            rows.append(cur)
            trend = new
            hi = lo = x
        if cur is not None and cur[3] < 0:
            if trend < 0:
                hit = x * _TH * _OS <= cur[2] * (_TH - 1) * _LONG_NUM
            else:
                hit = x * _TH * _OS >= cur[2] * (_TH + 1) * _SHORT_NUM
            if hit:
                cur[3] = i
    return pd.DataFrame(rows, columns=_TREND_COLS)


def _weekend_index(ts: pd.Timestamp) -> int:
    """Counter that steps every Saturday 12:00 UTC (market closed), so it differs across a weekend."""
    return int((ts - pd.Timestamp("2000-01-01 12:00", tz="UTC")) // pd.Timedelta(days=7))


def build_dc_trades(bars: pd.DataFrame, trends: pd.DataFrame, at_confirmation: bool = False) -> tuple[pd.DataFrame, dict]:
    """Contrarian trades (direction = -trend) and skip counts. at_confirmation=True is the descriptive variant that enters at the
    confirmation bar without the OSV filter."""
    idx = bars.index
    bo, ao = bars["bid_open"].to_numpy(), bars["ask_open"].to_numpy()
    one = pd.Timedelta(minutes=1)
    skips = {"coverage": 0, "reversed": 0, "no_exit": 0, "roll": 0, "spread": 0, "overlap": 0}
    rows, last_exit = [], None
    for tr in trends.itertuples(index=False):
        s = int(tr.conf_i if at_confirmation else tr.signal_i)
        if s < 0:
            continue
        i_en = _fill(idx, idx[s] + one)
        if i_en is None:
            skips["coverage"] += 1
            continue
        end = int(tr.end_i)
        if 0 <= end < i_en:
            skips["reversed"] += 1
            continue
        i_ex = int(idx.searchsorted(idx[end] + one, side="left")) if end >= 0 else len(idx)
        if i_ex >= len(idx):
            skips["no_exit"] += 1
            continue
        t_en, t_ex = idx[i_en], idx[i_ex]
        if _in_roll(t_en):
            skips["roll"] += 1
            continue
        spread = (ao[i_en] - bo[i_en]) / PIP
        if spread > MAX_ENTRY_SPREAD_PIPS + 1e-9:
            skips["spread"] += 1
            continue
        if last_exit is not None and t_en < last_exit:
            skips["overlap"] += 1
            continue
        d = -int(tr.trend)
        ret = ((bo[i_ex] + ao[i_ex]) - (bo[i_en] + ao[i_en])) / 2 / PIP
        net = ((bo[i_ex] - ao[i_en]) if d > 0 else (bo[i_en] - ao[i_ex])) / PIP
        rows.append({"signal_ts": idx[s], "entry_ts": t_en, "exit_ts": t_ex, "trading_date": trading_date(t_en), "direction": d,
                     "ret_pips": ret, "signed_pips": d * ret, "net_bidask_pips": net, "entry_spread_pips": spread,
                     "exit_spread_pips": (ao[i_ex] - bo[i_ex]) / PIP, "hold_min": (t_ex - t_en) / one,
                     "spans_weekend": _weekend_index(t_en) != _weekend_index(t_ex)})
        last_exit = t_ex
    return pd.DataFrame(rows, columns=_TRADE_COLS), skips


def max_drawdown(x) -> float:
    """Largest peak-to-trough fall of the cumulative sum (starting at 0), pips, >= 0."""
    cum = np.r_[0.0, np.cumsum(np.asarray(x, float))]
    return float((np.maximum.accumulate(cum) - cum).max())


def decide_b66(res: dict) -> str:
    """Pre-registered B66 rule (= E045/E047/E048/E049 thresholds)."""
    return decide_b48(res)


__all__ = ["MIN_EVENTS", "OSV_LONG", "OSV_SHORT", "THETA", "build_dc_trades", "close_units", "decide_b66", "evaluate",
           "find_trends", "max_drawdown"]
