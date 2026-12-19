from datetime import date, timedelta

import numpy as np
import pandas as pd

from fxresearch.data import PIP, synthetic_bars
from fxresearch.frama import ALPHA_MIN, N, N_OLD, W, build_daily, daily_hlc, frama
from fxresearch.tsmom import daily_quotes, decide_b16, evaluate


def _hlc(close, half_range=0.0):
    close = np.asarray(close, dtype=float)
    idx = pd.Index([date(2015, 1, 1) + timedelta(days=i) for i in range(len(close))], name="trading_date")
    return pd.DataFrame({"high": close + half_range, "low": close - half_range, "close": close}, index=idx)


def _q(mids, spread=0.4):
    h = _hlc(mids)
    return pd.DataFrame({"bid": h["close"] - spread * PIP / 2, "ask": h["close"] + spread * PIP / 2})


def test_constants_fixed():
    assert (N, N_OLD, N - N_OLD, W, ALPHA_MIN) == (131, 65, 66, -4.6, 0.01)


def test_hand_made_path():
    # n = 3, older part 1 date, recent part 2 dates
    h = pd.DataFrame({"high": [2.0, 3.0, 4.0, 6.0], "low": [1.0, 1.0, 2.0, 3.0], "close": [1.5, 2.0, 3.0, 5.0]},
                     index=_hlc(range(4)).index)
    f = frama(h, n=3, n_old=1)
    assert f["frama"].iloc[:2].isna().all() and f["frama"].iloc[2] == 3.0 and f["signal"].iloc[2] == 0
    # window rows 1..3: h1 = (3-1)/1 = 2, h2 = (6-2)/2 = 2, h = (6-1)/3
    dim = np.log2(4 / (5 / 3))
    alpha = np.exp(-4.6 * (dim - 1))
    assert abs(f["dim"].iloc[3] - dim) < 1e-12 and abs(f["alpha"].iloc[3] - alpha) < 1e-12
    assert abs(f["frama"].iloc[3] - (3 + alpha * 2)) < 1e-12
    assert f["signal"].iloc[3] == 1


def test_trend_signs_and_alpha_bounds():
    rng = np.random.default_rng(0)
    up = 1.1 + np.arange(300) * 5 * PIP + rng.normal(0, 2 * PIP, 300)
    for path, s in ((up, 1), (2.2 - up, -1)):
        f = frama(_hlc(path, 10 * PIP)).iloc[N + 20:]
        assert (f["signal"] == s).mean() > 0.9
        assert f["alpha"].between(0.01, 1).all()


def test_flat_path_and_alpha_one_keep_previous_signal():
    assert (frama(_hlc(np.full(140, 1.1)))["signal"] == 0).all()
    # a straight line with no daily range has Dim < 1 -> alpha = 1 -> F = C -> previous signal kept, no rounding noise
    f = frama(_hlc(1.1 + np.arange(200) * 3 * PIP))
    one = f["alpha"] == 1
    assert one.sum() > 0 and (f["signal"][one] == 0).all()


def test_daily_hlc_windows_and_missing_close():
    b = synthetic_bars("2024-03-04", "2024-03-20")  # spans the US clock change on 2024-03-10
    ny = b.index.tz_convert("America/New_York")
    gone = (np.array(ny.date) == date(2024, 3, 13)) & (ny.hour == 16) & (ny.minute < 5)
    b = b[~gone]
    q = daily_quotes(b)
    d = daily_hlc(b, q)
    assert date(2024, 3, 13) not in d.index and date(2024, 3, 14) in d.index
    for day, prev in ((date(2024, 3, 11), date(2024, 3, 8)), (date(2024, 3, 14), date(2024, 3, 12))):
        w = b[(b.index >= pd.Timestamp(f"{prev} 16:00", tz="America/New_York"))
              & (b.index < pd.Timestamp(f"{day} 16:00", tz="America/New_York"))]
        assert abs(d.loc[day, "high"] - ((w["bid_high"] + w["ask_high"]) / 2).max()) < 1e-12
        assert abs(d.loc[day, "low"] - ((w["bid_low"] + w["ask_low"]) / 2).min()) < 1e-12


def test_no_look_ahead_from_bars():
    b = synthetic_bars("2023-01-02", "2023-08-31")
    q = daily_quotes(b)
    full = frama(daily_hlc(b, q))
    d = full.index[-8]
    cut = pd.Timestamp(f"{d} 16:00", tz="America/New_York")
    changed = b.copy()
    px = [c for c in b.columns if c != "volume"]
    changed.loc[changed.index > cut, px] *= 1.05
    for other in (b[b.index <= cut], changed):
        oq = daily_quotes(other)
        part = frama(daily_hlc(other, oq))
        pd.testing.assert_frame_equal(part.loc[:d], full.loc[:d])


def test_build_daily_uses_next_return_and_counts_skips():
    mids = 1.1 + np.cumsum(np.random.default_rng(1).normal(0, 40 * PIP, 200))
    q = _q(mids)
    q.iloc[160] = np.nan
    valid = q.dropna()
    fr = frama(_hlc(mids, 20 * PIP).loc[valid.index])
    df, skips = build_daily(q, fr, q.index[150])
    assert skips == {"no_next": 1, "missing_now": 1, "missing_next": 1, "no_signal": 0} and len(df) == 47
    r = df.iloc[0]
    assert abs(r["ret_pips"] - (mids[151] - mids[150]) / PIP) < 1e-6
    assert r["signed_pips"] == r["signal"] * r["ret_pips"]
    # dates before the seed have no signal
    assert build_daily(q, fr, q.index[0])[1]["no_signal"] >= N


def test_random_walk_gives_no_signal():
    mids = 1.1 + np.cumsum(np.random.default_rng(4).normal(0, 45 * PIP, 1400))
    df, _ = build_daily(_q(mids), frama(_hlc(mids, 25 * PIP)), date(2015, 10, 1))
    assert len(df) > 1000
    assert decide_b16(evaluate(df["signed_pips"])) != "SIGNAL"
