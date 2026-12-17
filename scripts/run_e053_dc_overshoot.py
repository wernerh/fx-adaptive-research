"""E053: directional-change (0.1%) overshoot fade, exit at the opposite confirmation, DEV ONLY.

Pre-registered in experiments/2026-12-17_E053_dc_overshoot/ (backlog B66). Val and OOS untouched.
Decision: fxresearch.directional_change.decide_b66 on per-trade signed mid returns of trades entered 2015-08-01..2020-12-31
(NY entry trading date; date-cluster bootstrap, one-sided t-test). Legs, Jan-Jul 2015 (the source paper's applied period), years,
hold times, weekend trades, drawdown, the no-OSV variant and costs are descriptive only. Bars are restricted to dev trading dates
BEFORE any computation; the state machine runs from the first dev bar.

    python scripts/run_e053_dc_overshoot.py [--synthetic]
"""
import argparse
from datetime import date

import pandas as pd

from _common import ROOT, dump, load_bars
from fxresearch.directional_change import build_dc_trades, close_units, decide_b66, evaluate, find_trends, max_drawdown
from fxresearch.round_numbers import COMMISSION_RT_PIPS, SLIPPAGE_ENTRY_PIPS, cost_summary
from fxresearch.sessions import trading_date
from fxresearch.splits import DEFAULT_PLAN, SplitPlan

ap = argparse.ArgumentParser()
ap.add_argument("--synthetic", action="store_true")
args = ap.parse_args()

bars = load_bars(args.synthetic)
plan = SplitPlan(date(2024, 2, 29), date(2024, 3, 31), embargo_days=0) if args.synthetic else DEFAULT_PLAN
TEST_START = date(2024, 1, 8) if args.synthetic else date(2015, 8, 1)
td = pd.Index(trading_date(bars.index))
bars = bars[(plan.assign(td).to_numpy() == "dev")]
print("dev bars:", len(bars), bars.index.min(), "->", bars.index.max())


def _ev(frame):
    return evaluate(frame) if len(frame) >= 3 else {"n": int(len(frame))}


def _costs(frame):
    if len(frame) == 0:
        return {"n": 0}
    c = cost_summary(frame)
    net = frame["net_bidask_pips"] - (SLIPPAGE_ENTRY_PIPS + COMMISSION_RT_PIPS)
    c["mean_net_costs_x2_pips"] = round(float((frame["signed_pips"] - 2 * (frame["signed_pips"] - net)).mean()), 3)
    c["total_net_spec4_pips"] = round(float(net.sum()), 1)
    c["max_drawdown_net_spec4_pips"] = round(max_drawdown(net), 1)
    return c


trends = find_trends(close_units(bars))
all_tr, skips = build_dc_trades(bars, trends)
is_test = (all_tr["trading_date"] >= TEST_START).to_numpy(bool)
tr, warm = all_tr[is_test], all_tr[~is_test]
res = _ev(tr)
res["decision"] = decide_b66(res)

cnt = {"trends": int(len(trends)), "trends_with_signal": int((trends["signal_i"] >= 0).sum()),
       "signals_at_confirmation_bar": int((trends["signal_i"] == trends["conf_i"]).sum()),
       "trades_all_dev": int(len(all_tr)), "trades_tested": int(len(tr)), "trades_before_test_start": int(len(warm))}

v_all, v_skips = build_dc_trades(bars, trends, at_confirmation=True)
v_tr = v_all[(v_all["trading_date"] >= TEST_START).to_numpy(bool)]
desc = {"long_leg": _ev(tr[tr["direction"] > 0]), "short_leg": _ev(tr[tr["direction"] < 0]),
        "before_test_start_paper_period": {"result": _ev(warm), "cost_check": _costs(warm)},
        "no_osv_filter_entry_at_confirmation": {"result": _ev(v_tr), "cost_check": _costs(v_tr), "skips": v_skips}}
by_year = pd.DataFrame()
if len(tr):
    wk = tr["spans_weekend"].astype(bool)
    desc["share_spanning_weekend"] = round(float(wk.mean()), 4)
    desc["spanning_weekend"] = _ev(tr[wk])
    desc["not_spanning_weekend"] = _ev(tr[~wk])
    desc["hold_min_quantiles"] = {str(q): round(float(tr["hold_min"].quantile(q)), 1) for q in (0.05, 0.25, 0.5, 0.75, 0.95, 1.0)}
    desc["hold_min_mean"] = round(float(tr["hold_min"].mean()), 1)
    desc["worst_trade_pips"] = round(float(tr["signed_pips"].min()), 2)
    desc["best_trade_pips"] = round(float(tr["signed_pips"].max()), 2)
    desc["total_gross_mid_pips"] = round(float(tr["signed_pips"].sum()), 1)
    desc["max_drawdown_gross_mid_pips"] = round(max_drawdown(tr["signed_pips"]), 1)
    by_year = (tr.assign(year=pd.to_datetime(tr["trading_date"]).dt.year).groupby("year")
               .agg(n=("signed_pips", "size"), mean=("signed_pips", "mean"),
                    hit=("signed_pips", lambda s: (s > 0).mean())).round(3))
c = _costs(tr)

with pd.option_context("display.width", 250, "display.max_columns", 40):
    print("\nE053 DEV directional-change 0.1% overshoot fade (pre-registered rule, 1 trial):")
    print(pd.Series(res).to_string())
    print("counts:", cnt)
    print("skipped (all dev):", skips)
    print("\nDescriptive:")
    for k, v in desc.items():
        print(" ", k, ":", v)
    print("\nBy year (descriptive):\n", by_year.to_string())
    print("\nDEV cost check (descriptive; swap/carry NOT included):")
    print(pd.Series(c).to_string())
print("E053 decision B66:", res["decision"])

out_dir = ROOT / "backtests" / "validation_reports"
stem = "E053_synthetic_smoke" if args.synthetic else "E053_results"
dump({"result": res, "counts": cnt, "skips": skips, "descriptive": desc, "by_year": by_year.reset_index().to_dict(orient="records"),
      "cost_check": c, "test_start": str(TEST_START), "n_trials": 1, "blocks": ["dev"]}, out_dir / f"{stem}.json")
if not args.synthetic:
    all_tr.assign(tested=is_test).to_csv(out_dir / "E053_trades.csv", index=False)
