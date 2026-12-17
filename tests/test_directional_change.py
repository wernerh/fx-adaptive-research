"""E053 (B66) directional-change overshoot fade: state machine on hand-made paths, exact OSV levels, fills, skips, no look-ahead,
decision rule, no edge on random walks."""
import numpy as np
import pandas as pd
import pytest

from fxresearch.data import synthetic_bars
from fxresearch.directional_change import (MIN_EVENTS, OSV_LONG, OSV_SHORT, THETA, build_dc_trades, close_units, decide_b66,
                                           evaluate, find_trends, max_drawdown)

T0 = pd.Timestamp("2019-03-06 10:00", tz="UTC")   # Wednesday, 05:00 NY


def _frame(mid_close, start=T0, spread=0.00002, index=None):
    c = np.asarray(mid_close, float)
    o = np.r_[c[0], c[:-1]]
    idx = pd.date_range(start, periods=len(c), freq="1min") if index is None else index
    df = pd.DataFrame(index=pd.DatetimeIndex(idx, name="ts"))
    for f, v in (("open", o), ("high", np.maximum(o, c)), ("low", np.minimum(o, c)), ("close", c)):
        df[f"bid_{f}"] = v - spread / 2
        df[f"ask_{f}"] = v + spread / 2
    return df


def _naive_trends(c):
    """Independent float reference written from the pre-registered text."""
    out, trend, hi, lo = [], 0, c[0], c[0]
    for i in range(1, len(c)):
        x = c[i]
        if trend >= 0:
            hi = max(hi, x)
        if trend <= 0:
            lo = min(lo, x)
        if trend >= 0 and x <= hi * (1 - THETA) + 1e-9:
            if out:
                out[-1][3] = i
            out.append([-1, i, -1, -1, hi * (1 - THETA)])
            trend, lo = -1, x
        elif trend <= 0 and x >= lo * (1 + THETA) - 1e-9:
            if out:
                out[-1][3] = i
            out.append([1, i, -1, -1, lo * (1 + THETA)])
            trend, hi = 1, x
        if out and out[-1][2] < 0:
            osv = (x - out[-1][4]) / out[-1][4] / THETA
            if (trend < 0 and osv <= OSV_LONG + 1e-9) or (trend > 0 and osv >= OSV_SHORT - 1e-9):
                out[-1][2] = i
    return [r[:4] for r in out]


def test_constants():
    assert (MIN_EVENTS, THETA, OSV_LONG, OSV_SHORT) == (300, 0.001, -0.31, 0.10)


def test_state_machine_hand_path():
    # units: 200000 = mid 1.0. Up to 200200, down-confirm at <= 199999.8, long level <= 199937.8; then up from the low 199800:
    # up-confirm at >= 199999.8, short level >= 200019.8
    c = np.array([200000, 200100, 200200, 200000, 199999, 199938, 199937, 199800, 199999, 200000, 200019, 200020, 200100])
    t = find_trends(c)
    # bar 2: 200200 >= 200000 x 1.001 = 200200 confirms the initial uptrend exactly at the threshold
    assert t["trend"].tolist() == [1, -1, 1]
    assert t["conf_i"].tolist() == [2, 4, 9]
    assert t["ext_u"].tolist() == [200000, 200200, 199800]
    assert t["signal_i"].tolist() == [-1, 6, 11]
    assert t["end_i"].tolist() == [4, 9, -1]


def test_confirmation_bar_can_be_the_signal_bar():
    t = find_trends(np.array([200000, 199700]))
    assert t.iloc[0].tolist() == [-1, 1, 200000, 1, -1]


def test_matches_naive_reference():
    c = close_units(synthetic_bars(end="2024-01-20", seed=3))
    t = find_trends(c)
    assert len(t) > 50
    assert t[["trend", "conf_i", "signal_i", "end_i"]].to_numpy().tolist() == _naive_trends(c.astype(float))
    assert (t["trend"].to_numpy()[1:] == -t["trend"].to_numpy()[:-1]).all()


def test_fills_direction_and_costs():
    mid = np.array([1.0, 0.9970, 0.9960, 0.9971, 0.9975, 0.9975, 0.9975])
    b = _frame(mid)
    t = find_trends(close_units(b))
    assert t["signal_i"].tolist()[0] == 1 and t["end_i"].iloc[0] == 3      # 0.9971 >= 0.9960 x 1.001 = 0.996996
    tr, sk = build_dc_trades(b, t)
    r = tr.iloc[0]
    assert r["direction"] == 1
    assert r["entry_ts"] == T0 + pd.Timedelta(minutes=2) and r["exit_ts"] == T0 + pd.Timedelta(minutes=4)
    assert r["signed_pips"] == pytest.approx((0.9971 - 0.9970) * 1e4)
    assert r["net_bidask_pips"] == pytest.approx(r["signed_pips"] - 0.2)
    assert r["hold_min"] == 2 and not r["spans_weekend"]
    assert sk["no_exit"] == 1                                              # the short in the still-open uptrend


def test_stop_and_reverse_is_not_an_overlap():
    mid = np.array([1.0, 0.9970, 0.9960, 0.9975, 0.9975, 0.9950, 0.9950, 0.9950])
    tr, sk = build_dc_trades(_frame(mid), find_trends(close_units(_frame(mid))))
    assert tr["direction"].tolist() == [1, -1] and sk["overlap"] == 0
    assert tr["entry_ts"].iloc[1] == tr["exit_ts"].iloc[0]


@pytest.mark.parametrize("start,spread,key", [(T0, 0.00025, "spread"),
                                              (pd.Timestamp("2019-03-06 21:28", tz="UTC"), 0.00002, "roll")])
def test_spread_and_roll_skips(start, spread, key):
    mid = np.array([1.0, 0.9970, 0.9960, 0.9971, 0.9971, 0.9971])          # entry at start + 2 min (16:30 NY in the roll case)
    b = _frame(mid, start=start, spread=spread)
    tr, sk = build_dc_trades(b, find_trends(close_units(b)))
    assert sk[key] >= 1 and len(tr) == 0


def test_entry_gap_skipped_exit_gap_allowed_and_weekend_flag():
    fri = pd.Timestamp("2019-03-08 21:00", tz="UTC")                        # 16:00 NY
    sun = pd.Timestamp("2019-03-10 22:00", tz="UTC")
    mid = np.array([1.0, 0.9970, 0.9970, 0.9981, 0.9981, 0.9981])
    b = _frame(mid, index=[fri, fri + pd.Timedelta(minutes=1), sun, sun + pd.Timedelta(minutes=1), sun + pd.Timedelta(minutes=2),
                           sun + pd.Timedelta(minutes=3)])
    tr, sk = build_dc_trades(b, find_trends(close_units(b)))
    assert sk["coverage"] == 1 and len(tr) == 0                             # entry would be two days late
    b2 = _frame(mid, index=[fri - pd.Timedelta(minutes=2), fri - pd.Timedelta(minutes=1), fri, sun, sun + pd.Timedelta(minutes=10),
                            sun + pd.Timedelta(minutes=11)])
    tr2, _ = build_dc_trades(b2, find_trends(close_units(b2)))
    assert tr2["spans_weekend"].tolist() == [True]
    assert tr2["exit_ts"].iloc[0] == sun + pd.Timedelta(minutes=10)         # late exit fill is taken, not dropped


def test_reversed_before_entry_skipped():
    idx = [T0, T0 + pd.Timedelta(minutes=1), T0 + pd.Timedelta(minutes=2), T0 + pd.Timedelta(minutes=3)]
    b = _frame([1.0, 0.9970, 0.9981, 0.9981], index=idx)
    t = pd.DataFrame({"trend": [-1], "conf_i": [1], "ext_u": [200000], "signal_i": [1], "end_i": [1]})
    tr, sk = build_dc_trades(b, t)
    assert sk["reversed"] == 1 and len(tr) == 0


def test_no_look_ahead_by_truncation_and_alteration():
    b = synthetic_bars(end="2024-01-20", seed=5)
    full, _ = build_dc_trades(b, find_trends(close_units(b)))
    cut = len(b) // 2
    alt = b.copy()
    price_cols = [c for c in b.columns if c != "volume"]
    alt.iloc[cut:, [alt.columns.get_loc(c) for c in price_cols]] *= 1.01
    t_full, t_cut, t_alt = (find_trends(close_units(x)) for x in (b, b.iloc[:cut], alt))
    for t in (t_cut, t_alt):
        for col in ("conf_i", "signal_i", "end_i"):
            a = [v for v in t_full[col] if 0 <= v < cut]
            assert a == [v for v in t[col] if 0 <= v < cut] and len(a) > 10
    part, _ = build_dc_trades(b.iloc[:cut], t_cut)
    pd.testing.assert_frame_equal(part, full.iloc[:len(part)])


def test_max_drawdown():
    assert max_drawdown([1, -3, 1, -2, 5]) == 4
    assert max_drawdown([-2.0]) == 2 and max_drawdown([1.0, 1.0]) == 0


def test_decision_rule():
    base = {"n": 300, "mean_pips": 1.2, "t_p_one_sided": 0.01, "mean_ci95_date_cluster_boot": (0.1, 2.0)}
    assert decide_b66(base) == "SIGNAL"
    assert decide_b66({**base, "n": 299}) == "NONE"
    assert decide_b66({**base, "mean_pips": 1.0}) == "WEAK"
    assert decide_b66({**base, "mean_ci95_date_cluster_boot": (-0.1, 2.0)}) == "WEAK"
    assert decide_b66({**base, "mean_ci95_date_cluster_boot": (-0.1, 2.0), "t_p_one_sided": 0.06}) == "NONE"
    assert decide_b66({**base, "mean_pips": -0.5}) == "NONE"


def test_no_edge_on_random_walks():
    z, net = [], []
    for seed in range(6):
        b = synthetic_bars(end="2024-08-31", seed=seed)
        tr, _ = build_dc_trades(b, find_trends(close_units(b)))
        r = evaluate(tr)
        assert r["n"] >= MIN_EVENTS and decide_b66(r) != "SIGNAL"
        z.append(r["t_stat"])
        net.append(tr["net_bidask_pips"].mean() - tr["signed_pips"].mean())
    assert abs(np.sum(z) / np.sqrt(len(z))) < 3
    assert np.allclose(net, -0.3, atol=1e-6)
