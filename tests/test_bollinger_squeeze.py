"""E055 (B68) Bollinger squeeze breakout: H1 bars, BB width / percentile / ATR on hand-made series, no look-ahead in signals,
trade exits on hand-made paths (stop first, gap, target, time, end), skips, decision rule, no SIGNAL on a random walk."""
import numpy as np
import pandas as pd

from fxresearch.bollinger_squeeze import (MIN_EVENTS, build_trades, decide_b68, evaluate, h1_bars, indicators, signals,
                                          wilder_atr)
from fxresearch.data import PIP, synthetic_bars

HALF = 0.00001
DAY = pd.Timestamp("2019-03-06 00:00", tz="UTC")   # Wednesday; NY = UTC-5


def _bars(idx, o, h, lo, c, half=HALF):
    df = pd.DataFrame(index=pd.DatetimeIndex(idx, name="ts"))
    for f, v in zip(("open", "high", "low", "close"), (o, h, lo, c)):
        v = np.asarray(v, float)
        df[f"bid_{f}"] = v - half
        df[f"ask_{f}"] = v + half
    df["volume"] = 100
    return df


def _flat(idx, price=1.1):
    p = np.full(len(idx), price)
    return _bars(idx, p, p, p, p)


def test_h1_bars_mid_ohlc_and_min_count():
    idx = pd.date_range(DAY, periods=60, freq="1min").append(pd.date_range(DAY + pd.Timedelta(hours=1), periods=29, freq="1min"))
    n = len(idx)
    c = 1.1 + np.arange(n) * PIP
    b = _bars(idx, c - 0.5 * PIP, c + 2 * PIP, c - 3 * PIP, c)
    h1 = h1_bars(b)
    assert len(h1) == 1                       # second hour has 29 bars -> dropped
    r = h1.iloc[0]
    assert np.isclose(r["open"], c[0] - 0.5 * PIP) and np.isclose(r["close"], c[59])
    assert np.isclose(r["high"], c[59] + 2 * PIP) and np.isclose(r["low"], c[0] - 3 * PIP)
    assert r["first_i"] == 0 and r["last_i"] == 59


def test_wilder_atr_hand_series():
    h = np.array([2.0] * 14 + [5.0])
    lo = np.array([1.0] * 14 + [1.0])
    c = np.array([1.5] * 15)
    atr = wilder_atr(h, lo, c, 14)
    assert np.isnan(atr[12]) and np.isclose(atr[13], 1.0)
    assert np.isclose(atr[14], (13 * 1.0 + 4.0) / 14)


def test_bb_width_percentile_and_squeeze():
    n = 200
    idx = pd.date_range(DAY, periods=n, freq="1h")
    rng = np.random.default_rng(1)
    c = 1.1 + np.cumsum(rng.normal(0, 5 * PIP, n))
    h1 = pd.DataFrame({"open": c, "high": c + PIP, "low": c - PIP, "close": c}, index=idx)
    ind = indicators(h1)
    i = 150
    w = c[i - 19:i + 1]
    assert np.isclose(ind["width"].iat[i], 4 * w.std(ddof=0))
    wwin = ind["width"].to_numpy()[i - 119:i + 1]
    assert np.isclose(ind["w_p10"].iat[i], np.percentile(wwin, 10))
    assert ind["squeeze"].iat[i] == (ind["width"].iat[i] <= np.percentile(wwin, 10))
    assert not ind["squeeze"].iloc[:138].any()   # percentile needs 120 widths, widths need 20 closes


def _h1_frame(c):
    idx = pd.date_range(DAY, periods=len(c), freq="1h")
    c = np.asarray(c, float)
    return pd.DataFrame({"open": c, "high": c + PIP, "low": c - PIP, "close": c}, index=idx)


def test_signal_needs_recent_squeeze_and_band_break():
    # noisy, then quiet (squeeze), then a jump up on bar 170
    rng = np.random.default_rng(2)
    c = list(1.1 + np.cumsum(rng.normal(0, 8 * PIP, 160)))
    c += [c[-1] + ((-1) ** k) * 0.2 * PIP for k in range(10)]
    c += [c[-1] + 30 * PIP]
    h1 = _h1_frame(c)
    ind = indicators(h1)
    assert ind["squeeze"].iloc[164:170].any()
    s = signals(h1, ind)
    assert s.iat[170] == 1
    s_nogate = signals(h1, ind, require_squeeze=False)
    assert (s_nogate.abs() >= s.abs()).all()
    # without any squeeze in j-6..j-1 there is no gated signal
    sq = ind.copy()
    sq.loc[:, "squeeze"] = False
    assert (signals(h1, sq) == 0).all()


def test_no_look_ahead_truncation():
    rng = np.random.default_rng(3)
    c = 1.1 + np.cumsum(rng.normal(0, 6 * PIP, 600))
    h1 = _h1_frame(c)
    full = signals(h1, indicators(h1))
    for j in (200, 333, 480, 599):
        part = h1.iloc[:j + 1]
        assert signals(part, indicators(part)).iat[j] == full.iat[j]


def _trade_setup(path_o, path_h, path_l, n_hours=60):
    """1-minute bars for n_hours full hours; the hand path starts at the first bar of hour 1 (entry bar)."""
    idx = pd.date_range(DAY, periods=n_hours * 60, freq="1min")
    p = np.full(len(idx), 1.1)
    o, h, lo, c = p.copy(), p.copy(), p.copy(), p.copy()
    k = len(path_o)
    o[60:60 + k], h[60:60 + k], lo[60:60 + k] = path_o, path_h, path_l
    c[60:60 + k] = path_o
    b = _bars(idx, o, h, lo, c)
    h1 = h1_bars(b)
    ind = pd.DataFrame({"atr": np.full(len(h1), 5 * PIP)}, index=h1.index)   # stop 10 pips, target 30 pips
    return b, h1, ind


def _sig(h1, j=0, d=1):
    s = pd.Series(0, index=h1.index)
    s.iat[j] = d
    return s


def test_stop_first_when_both_in_one_minute():
    b, h1, ind = _trade_setup([1.1, 1.1], [1.1, 1.1 + 40 * PIP], [1.1, 1.1 - 20 * PIP])
    tr, _ = build_trades(b, h1, ind, _sig(h1))
    assert tr["exit_kind"].iat[0] == "stop" and np.isclose(tr["signed_pips"].iat[0], -10.0)
    assert tr["entry_ts"].iat[0] == DAY + pd.Timedelta(hours=1)


def test_stop_gap_fills_at_open_and_target_at_level():
    b, h1, ind = _trade_setup([1.1, 1.1 - 15 * PIP], [1.1, 1.1 - 15 * PIP], [1.1, 1.1 - 15 * PIP])
    tr, _ = build_trades(b, h1, ind, _sig(h1))
    assert tr["exit_kind"].iat[0] == "stop" and np.isclose(tr["signed_pips"].iat[0], -15.0)
    b, h1, ind = _trade_setup([1.1, 1.1 + 50 * PIP], [1.1, 1.1 + 50 * PIP], [1.1, 1.1 + 50 * PIP])
    tr, _ = build_trades(b, h1, ind, _sig(h1))
    assert tr["exit_kind"].iat[0] == "target" and np.isclose(tr["signed_pips"].iat[0], 30.0)
    # short mirror
    b, h1, ind = _trade_setup([1.1, 1.1], [1.1, 1.1], [1.1, 1.1 - 31 * PIP])
    tr, _ = build_trades(b, h1, ind, _sig(h1, d=-1))
    assert tr["exit_kind"].iat[0] == "target" and np.isclose(tr["signed_pips"].iat[0], 30.0)


def test_time_exit_after_48_h1_bars_and_end_close():
    b, h1, ind = _trade_setup([1.1, 1.1 + 3 * PIP], [1.1, 1.1 + 3 * PIP], [1.1, 1.1 + 3 * PIP])
    b.loc[b.index[61]:, ["bid_open", "bid_high", "bid_low", "bid_close"]] = 1.1 + 3 * PIP - HALF
    b.loc[b.index[61]:, ["ask_open", "ask_high", "ask_low", "ask_close"]] = 1.1 + 3 * PIP + HALF
    h1 = h1_bars(b)
    tr, _ = build_trades(b, h1, ind, _sig(h1))
    assert tr["exit_kind"].iat[0] == "time"
    assert tr["exit_ts"].iat[0] == DAY + pd.Timedelta(hours=1 + 48)
    assert np.isclose(tr["signed_pips"].iat[0], 3.0)
    short = b.iloc[: 30 * 60]
    h1s = h1_bars(short)
    tr, _ = build_trades(short, h1s, ind.iloc[:len(h1s)], _sig(h1s))
    assert tr["exit_kind"].iat[0] == "end"


def test_overlap_roll_spread_coverage_skips():
    b, h1, ind = _trade_setup([1.1], [1.1], [1.1])
    s = pd.Series(0, index=h1.index)
    s.iat[0], s.iat[1] = 1, -1                      # second signal while first position open (time exit at hour 49)
    tr, sk = build_trades(b, h1, ind, s)
    assert len(tr) == 1 and sk["overlap"] == 1
    # roll: entry at 21:00 UTC = 16:00 NY is fine; 22:00 UTC = 17:00 NY is inside [16:30, 18:30)
    s = pd.Series(0, index=h1.index)
    s.iat[21] = 1
    _, sk = build_trades(b, h1, ind, s)
    assert sk["roll"] == 1
    wide = b.copy()
    wide.loc[wide.index[60], "ask_open"] += 3 * PIP
    _, sk = build_trades(wide, h1, ind, _sig(h1))
    assert sk["spread"] == 1
    gap = b.drop(b.index[60:70])
    h1g = h1_bars(gap)
    _, sk = build_trades(gap, h1g, ind.iloc[:len(h1g)], _sig(h1g))
    assert sk["coverage"] == 1


def test_decision_rule():
    assert decide_b68({"n": MIN_EVENTS - 1, "mean_pips": 5, "t_p_one_sided": 0.0, "mean_ci95_date_cluster_boot": (1, 9)}) == "NONE"
    assert decide_b68({"n": 400, "mean_pips": 1.2, "t_p_one_sided": 0.01, "mean_ci95_date_cluster_boot": (0.2, 2)}) == "SIGNAL"
    assert decide_b68({"n": 400, "mean_pips": 0.8, "t_p_one_sided": 0.01, "mean_ci95_date_cluster_boot": (0.2, 2)}) == "WEAK"
    assert decide_b68({"n": 400, "mean_pips": 0.8, "t_p_one_sided": 0.3, "mean_ci95_date_cluster_boot": (-0.2, 2)}) == "NONE"


def test_no_signal_on_random_walk():
    bars = synthetic_bars("2024-01-01", "2024-07-01", seed=11)
    h1 = h1_bars(bars)
    ind = indicators(h1)
    tr, _ = build_trades(bars, h1, ind, signals(h1, ind))
    assert len(tr) > 10
    res = evaluate(tr) if len(tr) >= 3 else {"n": len(tr)}
    assert decide_b68(res) != "SIGNAL"
