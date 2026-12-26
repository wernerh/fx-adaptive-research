"""E055 (backlog B68): Bollinger-band squeeze breakout on H1 EUR/USD, dev only.

Definitions fixed in the backlog (R941) and pre-registered 2026-12-26 R942, before any run.

* H1 bars: clock hours in UTC built from 1-minute mid bars (mid = (bid + ask) / 2) opening in [h, h+1). open = first mid open,
  close = last mid close, high = max mid high, low = min mid low (mid high/low = (bid_high + ask_high) / 2 etc.). Hours with
  fewer than 30 one-minute bars are dropped; indicators run over the remaining bars in order.
* BB(20, 2.0) on H1 close with population SD; W = upper - lower. Squeeze at bar i if W(i) <= 10th percentile (numpy linear)
  of W over bars i-119..i. ATR(14) Wilder: TR(0) = high - low, TR(i) = max(h - l, |h - c(i-1)|, |l - c(i-1)|); ATR(13) =
  mean TR(0..13), then ATR(i) = (13 ATR(i-1) + TR(i)) / 14.
* Signal at H1 bar j: a squeeze at any bar in j-6..j-1 and close(j) > upper(j) -> long; close(j) < lower(j) -> short.
* Trade: entry = mid open of the first 1-minute bar at or after (last 1-minute bar of H1 bar j) + 1 min, <= + 5 min, else
  `coverage` skip. Stop = 2 x ATR(14)(j) from entry mid, target = 3 x stop distance, on mid. From the entry bar onward (its
  high/low come after its open) a mid low/high crossing the level exits the trade: stop first if both in one minute; a stop
  gapped through fills at that minute's mid open; a target fills at its level (SPEC 4: no positive slippage). Else time exit at
  the mid open of the first 1-minute bar of the 48th valid H1 bar after the H1 bar holding the entry. A position still open at
  the end of the bars is closed at the last bar's mid close (`end`).
* Skips, counted under the first failing check: `overlap` (signal stamp before the open position's exit), `coverage`, `roll`
  (entry NY time in [16:30, 18:30)), `spread` (entry spread > 2.0 pips).
* Cluster = NY trading date (17:00 roll) of the entry. Decision = `post_jump.decide_b48` (E045/E047-E049/E053 thresholds).

Signal(j) uses H1 bars up to j only; the trade path uses 1-minute bars from the entry onward only.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from .data import PIP
from .post_jump import decide_b48, evaluate
from .round_numbers import COMMISSION_RT_PIPS, MAX_ENTRY_SPREAD_PIPS, SLIPPAGE_ENTRY_PIPS, _fill, _in_roll
from .sessions import trading_date

MIN_EVENTS = 300
MIN_MINUTES_PER_HOUR = 30
BB_N, BB_K = 20, 2.0
PCT_WINDOW, PCT_Q = 120, 10.0
SQUEEZE_LOOKBACK = 6
ATR_N = 14
STOP_ATR = 2.0
TARGET_R = 3.0
TIME_EXIT_H1 = 48
SLIPPAGE_STOP_PIPS = 0.1        # SPEC 4: slippage on stop exits (descriptive costs only)

_TRADE_COLS = ["signal_ts", "entry_ts", "exit_ts", "trading_date", "direction", "exit_kind", "atr_pips", "ret_pips",
               "signed_pips", "net_bidask_pips", "net_spec4_pips", "entry_spread_pips", "exit_spread_pips", "hold_min"]


def h1_bars(bars: pd.DataFrame) -> pd.DataFrame:
    """Mid H1 bars (UTC clock hours) with >= 30 one-minute bars; columns open/high/low/close/n/first_i/last_i (positions in
    `bars`)."""
    mo = (bars["bid_open"].to_numpy() + bars["ask_open"].to_numpy()) / 2
    mh = (bars["bid_high"].to_numpy() + bars["ask_high"].to_numpy()) / 2
    ml = (bars["bid_low"].to_numpy() + bars["ask_low"].to_numpy()) / 2
    mc = (bars["bid_close"].to_numpy() + bars["ask_close"].to_numpy()) / 2
    hour = bars.index.floor("h")
    df = pd.DataFrame({"hour": hour, "o": mo, "h": mh, "l": ml, "c": mc, "pos": np.arange(len(bars))})
    g = df.groupby("hour", sort=True)
    out = pd.DataFrame({"open": g["o"].first(), "high": g["h"].max(), "low": g["l"].min(), "close": g["c"].last(),
                        "n": g["o"].size(), "first_i": g["pos"].first(), "last_i": g["pos"].last()})
    return out[out["n"] >= MIN_MINUTES_PER_HOUR]


def wilder_atr(high, low, close, n: int = ATR_N) -> np.ndarray:
    h, lo, c = (np.asarray(x, float) for x in (high, low, close))
    tr = h - lo
    if len(tr) > 1:
        pc = c[:-1]
        tr[1:] = np.maximum.reduce([h[1:] - lo[1:], np.abs(h[1:] - pc), np.abs(lo[1:] - pc)])
    atr = np.full(len(tr), np.nan)
    if len(tr) >= n:
        atr[n - 1] = tr[:n].mean()
        for i in range(n, len(tr)):
            atr[i] = (atr[i - 1] * (n - 1) + tr[i]) / n
    return atr


def indicators(h1: pd.DataFrame) -> pd.DataFrame:
    c = h1["close"]
    ma = c.rolling(BB_N).mean()
    sd = c.rolling(BB_N).std(ddof=0)
    out = pd.DataFrame(index=h1.index)
    out["upper"] = ma + BB_K * sd
    out["lower"] = ma - BB_K * sd
    out["width"] = out["upper"] - out["lower"]
    out["w_p10"] = out["width"].rolling(PCT_WINDOW).quantile(PCT_Q / 100, interpolation="linear")
    out["squeeze"] = (out["width"] <= out["w_p10"]) & out["w_p10"].notna()
    out["atr"] = wilder_atr(h1["high"], h1["low"], c)
    return out


def signals(h1: pd.DataFrame, ind: pd.DataFrame, require_squeeze: bool = True) -> pd.Series:
    """+1 / -1 / 0 per H1 bar. require_squeeze=False is the descriptive no-gate variant."""
    c = h1["close"]
    recent = ind["squeeze"].astype(float).shift(1).rolling(SQUEEZE_LOOKBACK, min_periods=1).max().fillna(0) > 0
    valid = ind["upper"].notna() & ind["atr"].notna()
    if require_squeeze:
        valid &= recent & ind["w_p10"].notna()
    s = np.where(valid & (c > ind["upper"]), 1, np.where(valid & (c < ind["lower"]), -1, 0))
    return pd.Series(s.astype(int), index=h1.index)


def build_trades(bars: pd.DataFrame, h1: pd.DataFrame, ind: pd.DataFrame, sig: pd.Series) -> tuple[pd.DataFrame, dict]:
    idx = bars.index
    bo, ao = bars["bid_open"].to_numpy(), bars["ask_open"].to_numpy()
    mo = (bo + ao) / 2
    mh = (bars["bid_high"].to_numpy() + bars["ask_high"].to_numpy()) / 2
    ml = (bars["bid_low"].to_numpy() + bars["ask_low"].to_numpy()) / 2
    mc = (bars["bid_close"].to_numpy() + bars["ask_close"].to_numpy()) / 2
    h1_start = h1.index
    h1_first = h1["first_i"].to_numpy()
    h1_last = h1["last_i"].to_numpy()
    atr = ind["atr"].to_numpy()
    one = pd.Timedelta(minutes=1)
    skips = {"overlap": 0, "coverage": 0, "roll": 0, "spread": 0}
    rows, last_exit = [], None
    for j in np.flatnonzero(sig.to_numpy() != 0):
        d = int(sig.iat[j])
        stamp = idx[h1_last[j]] + one
        if last_exit is not None and stamp < last_exit:
            skips["overlap"] += 1
            continue
        i_en = _fill(idx, stamp)
        if i_en is None:
            skips["coverage"] += 1
            continue
        t_en = idx[i_en]
        if _in_roll(t_en):
            skips["roll"] += 1
            continue
        spread = (ao[i_en] - bo[i_en]) / PIP
        if spread > MAX_ENTRY_SPREAD_PIPS + 1e-9:
            skips["spread"] += 1
            continue
        entry = mo[i_en]
        dist = STOP_ATR * atr[j]
        stop, target = entry - d * dist, entry + d * TARGET_R * dist
        # H1 bar holding the entry (or the first valid H1 bar after it), then the 48th valid H1 bar after that one
        k = int(h1_start.searchsorted(t_en.floor("h"), side="left"))
        k_time = k + TIME_EXIT_H1
        i_time = int(h1_first[k_time]) if k_time < len(h1) else len(idx)
        kind, i_ex, px = None, None, None
        for i in range(i_en, i_time):
            hit_stop = ml[i] <= stop if d > 0 else mh[i] >= stop
            if hit_stop:
                gap = mo[i] <= stop if d > 0 else mo[i] >= stop
                kind, i_ex, px = "stop", i, (mo[i] if gap else stop)
                break
            hit_tgt = mh[i] >= target if d > 0 else ml[i] <= target
            if hit_tgt:
                kind, i_ex, px = "target", i, target
                break
        if kind is None:
            if i_time < len(idx):
                kind, i_ex, px = "time", i_time, mo[i_time]
            else:
                kind, i_ex, px = "end", len(idx) - 1, mc[-1]
        ret = (px - entry) / PIP
        ex_spread = (ao[i_ex] - bo[i_ex]) / PIP
        net = d * ret - spread / 2 - ex_spread / 2
        net4 = net - SLIPPAGE_ENTRY_PIPS - COMMISSION_RT_PIPS - (SLIPPAGE_STOP_PIPS if kind == "stop" else 0.0)
        t_ex = idx[i_ex] + (one if kind == "end" else pd.Timedelta(0))
        rows.append({"signal_ts": stamp, "entry_ts": t_en, "exit_ts": t_ex, "trading_date": trading_date(t_en), "direction": d,
                     "exit_kind": kind, "atr_pips": atr[j] / PIP, "ret_pips": ret, "signed_pips": d * ret,
                     "net_bidask_pips": net, "net_spec4_pips": net4, "entry_spread_pips": spread,
                     "exit_spread_pips": ex_spread, "hold_min": (t_ex - t_en) / one})
        last_exit = t_ex
    return pd.DataFrame(rows, columns=_TRADE_COLS), skips


def cost_summary(tr: pd.DataFrame) -> dict:
    if len(tr) == 0:
        return {"n": 0}
    g = tr["signed_pips"]
    cost = g - tr["net_spec4_pips"]
    wins, losses = tr.loc[tr["net_spec4_pips"] > 0, "net_spec4_pips"].sum(), -tr.loc[tr["net_spec4_pips"] < 0, "net_spec4_pips"].sum()
    return {"n": int(len(tr)), "mean_signed_mid_pips": round(float(g.mean()), 3),
            "mean_net_bidask_pips": round(float(tr["net_bidask_pips"].mean()), 3),
            "mean_net_spec4_pips": round(float(tr["net_spec4_pips"].mean()), 3),
            "mean_net_costs_x1_5_pips": round(float((g - 1.5 * cost).mean()), 3),
            "mean_net_costs_x2_pips": round(float((g - 2 * cost).mean()), 3),
            "net_spec4_hit_rate": round(float((tr["net_spec4_pips"] > 0).mean()), 4),
            "net_spec4_profit_factor": round(float(wins / losses), 3) if losses > 0 else None,
            "median_entry_spread_pips": round(float(tr["entry_spread_pips"].median()), 3)}


def decide_b68(res: dict) -> str:
    """Pre-registered B68 rule (= E045/E047-E049/E053 thresholds)."""
    return decide_b48(res)


__all__ = ["MIN_EVENTS", "build_trades", "cost_summary", "decide_b68", "evaluate", "h1_bars", "indicators", "signals",
           "wilder_atr"]
