"""E055: Bollinger-band squeeze breakout on H1 EUR/USD (BB 20/2, squeeze = width <= 10th pct of 120 bars within 6 bars),
2 ATR stop, 3R target, 48 H1-bar time exit, DEV ONLY.

Pre-registered in experiments/2026-12-26_E055_bollinger_squeeze/ (backlog B68). Val and OOS untouched.
Decision: fxresearch.bollinger_squeeze.decide_b68 on per-trade signed mid returns of trades entered 2015-02-01..2020-12-31
(NY entry trading date; date-cluster bootstrap, one-sided t-test). Legs, exit kinds, years, hit rate, profit factor, costs and the
no-squeeze-gate variant are descriptive only. Bars are restricted to dev trading dates BEFORE any computation.

    python scripts/run_e055_bollinger_squeeze.py [--synthetic]
"""
import argparse
from datetime import date

import pandas as pd

from _common import ROOT, dump, load_bars
from fxresearch.bollinger_squeeze import build_trades, cost_summary, decide_b68, evaluate, h1_bars, indicators, signals
from fxresearch.sessions import trading_date
from fxresearch.splits import DEFAULT_PLAN, SplitPlan

ap = argparse.ArgumentParser()
ap.add_argument("--synthetic", action="store_true")
args = ap.parse_args()

bars = load_bars(args.synthetic)
plan = SplitPlan(date(2024, 2, 29), date(2024, 3, 31), embargo_days=0) if args.synthetic else DEFAULT_PLAN
TEST_START = date(2024, 1, 15) if args.synthetic else date(2015, 2, 1)
td = pd.Index(trading_date(bars.index))
bars = bars[(plan.assign(td).to_numpy() == "dev")]
print("dev bars:", len(bars), bars.index.min(), "->", bars.index.max())


def _ev(frame):
    return evaluate(frame) if len(frame) >= 3 else {"n": int(len(frame))}


def _split(all_tr):
    t = (all_tr["trading_date"] >= TEST_START).to_numpy(bool)
    return all_tr[t], all_tr[~t]


h1 = h1_bars(bars)
ind = indicators(h1)
sig = signals(h1, ind)
all_tr, skips = build_trades(bars, h1, ind, sig)
tr, warm = _split(all_tr)
res = _ev(tr)
res["decision"] = decide_b68(res)

cnt = {"h1_bars": int(len(h1)), "squeeze_bars": int(ind["squeeze"].sum()), "signals": int((sig != 0).sum()),
       "long_signals": int((sig > 0).sum()), "short_signals": int((sig < 0).sum()), "trades_all_dev": int(len(all_tr)),
       "trades_tested": int(len(tr)), "trades_before_test_start": int(len(warm))}

sig_ng = signals(h1, ind, require_squeeze=False)
ng_all, ng_skips = build_trades(bars, h1, ind, sig_ng)
ng_tr, _ = _split(ng_all)
desc = {"long_leg": _ev(tr[tr["direction"] > 0]), "short_leg": _ev(tr[tr["direction"] < 0]),
        "no_squeeze_gate_variant": {"result": _ev(ng_tr), "cost_check": cost_summary(ng_tr), "skips": ng_skips,
                                    "signals": int((sig_ng != 0).sum())}}
by_year = pd.DataFrame()
if len(tr):
    desc["exit_kinds"] = {k: _ev(tr[tr["exit_kind"] == k]) for k in ("stop", "target", "time", "end")}
    desc["exit_kind_counts"] = {k: int(v) for k, v in tr["exit_kind"].value_counts().items()}
    desc["hold_min_quantiles"] = {str(q): round(float(tr["hold_min"].quantile(q)), 1) for q in (0.05, 0.25, 0.5, 0.75, 0.95, 1.0)}
    desc["atr_pips_quantiles"] = {str(q): round(float(tr["atr_pips"].quantile(q)), 2) for q in (0.05, 0.5, 0.95)}
    gw, gl = tr.loc[tr["signed_pips"] > 0, "signed_pips"].sum(), -tr.loc[tr["signed_pips"] < 0, "signed_pips"].sum()
    desc["gross_mid_profit_factor"] = round(float(gw / gl), 3) if gl > 0 else None
    desc["total_gross_mid_pips"] = round(float(tr["signed_pips"].sum()), 1)
    by_year = (tr.assign(year=pd.to_datetime(tr["trading_date"]).dt.year).groupby("year")
               .agg(n=("signed_pips", "size"), mean=("signed_pips", "mean"),
                    hit=("signed_pips", lambda s: (s > 0).mean())).round(3))
c = cost_summary(tr)

with pd.option_context("display.width", 250, "display.max_columns", 40):
    print("\nE055 DEV H1 Bollinger squeeze breakout (pre-registered rule, 1 trial):")
    print(pd.Series(res).to_string())
    print("counts:", cnt)
    print("skipped (all dev):", skips)
    print("\nDescriptive:")
    for k, v in desc.items():
        print(" ", k, ":", v)
    print("\nBy year (descriptive):\n", by_year.to_string())
    print("\nDEV cost check (descriptive; swap/carry NOT included):")
    print(pd.Series(c).to_string())
print("E055 decision B68:", res["decision"])

out_dir = ROOT / "backtests" / "validation_reports"
stem = "E055_synthetic_smoke" if args.synthetic else "E055_results"
dump({"result": res, "counts": cnt, "skips": skips, "descriptive": desc, "by_year": by_year.reset_index().to_dict(orient="records"),
      "cost_check": c, "test_start": str(TEST_START), "n_trials": 1, "blocks": ["dev"]}, out_dir / f"{stem}.json")
if not args.synthetic:
    all_tr.assign(tested=(all_tr["trading_date"] >= TEST_START)).to_csv(out_dir / "E055_trades.csv", index=False)
