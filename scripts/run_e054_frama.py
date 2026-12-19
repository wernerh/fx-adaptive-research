"""E054 (B67): FRAMA (N = 131) close/average rule, daily EUR/USD, 16:00 NY hold, DEV ONLY, 1 trial.

Pre-registered in experiments/2026-12-19_E054_frama/ (backlog B67, R856). Val and OOS untouched.
Bars are restricted to dev trading dates BEFORE any computation. Decision: fxresearch.tsmom.decide_b16 on daily signed
mid returns from the first trading date of 2016. 2015 is warm-up only. Everything else is descriptive.

    python scripts/run_e054_frama.py [--synthetic]
"""
import argparse
from datetime import date

import pandas as pd

from _common import ROOT, dump, load_bars
from fxresearch.data import synthetic_bars
from fxresearch.frama import N, N_OLD, W, build_daily, daily_hlc, frama
from fxresearch.sessions import trading_date
from fxresearch.splits import DEFAULT_PLAN, SplitPlan
from fxresearch.tsmom import build_daily as tsmom_daily
from fxresearch.tsmom import cost_summary, daily_quotes, decide_b16, evaluate, position_runs

ap = argparse.ArgumentParser()
ap.add_argument("--synthetic", action="store_true")
args = ap.parse_args()

if args.synthetic:
    bars = synthetic_bars("2023-01-02", "2024-06-28")
    plan = SplitPlan(date(2024, 6, 28), date(2024, 7, 31), embargo_days=0)
    test_start = date(2024, 1, 1)
else:
    bars = load_bars(False)
    plan = DEFAULT_PLAN
    test_start = date(2016, 1, 1)
td = pd.Index(trading_date(bars.index))
bars = bars[(plan.assign(td).to_numpy() == "dev")]
print("dev bars:", len(bars), bars.index.min(), "->", bars.index.max())

q = daily_quotes(bars)
fr = frama(daily_hlc(bars, q))
df, skips = build_daily(q, fr, test_start)
res = evaluate(df["signed_pips"])
res["decision"] = decide_b16(res)

desc = {}
for lab, sub in (("long_days", df[df["signal"] > 0]), ("short_days", df[df["signal"] < 0])):
    desc[lab] = {"n": int(len(sub)), "mean_signed_pips": round(float(sub["signed_pips"].mean()), 3) if len(sub) else None}
desc["buy_and_hold_mean_pips_per_day"] = round(float(df["ret_pips"].mean()), 3)
desc["mean_dim"] = round(float(df["dim"].mean()), 4)
desc["mean_alpha"] = round(float(df["alpha"].mean()), 4)
desc["median_alpha"] = round(float(df["alpha"].median()), 4)
desc["abs_gap_median_pips"] = round(float(df["gap_pips"].abs().median()), 2)
ts, _ = tsmom_daily(q)
m = df[["date", "signal", "signed_pips"]].merge(ts[["date", "signal", "signed_pips"]], on="date", suffixes=("", "_tsmom"))
desc["tsmom_e019_same_dates"] = {
    "n": int(len(m)),
    "tsmom_mean_signed_pips": round(float(m["signed_pips_tsmom"].mean()), 3) if len(m) else None,
    "e054_mean_signed_pips_on_these_dates": round(float(m["signed_pips"].mean()), 3) if len(m) else None,
    "signal_agreement": round(float((m["signal"] == m["signal_tsmom"]).mean()), 4) if len(m) else None,
}
d2 = df.assign(year=pd.to_datetime(df["date"]).dt.year, flip=(df["signal"] != df["signal"].shift()) & df["signal"].shift().notna())
by_year = (d2.groupby("year").agg(n=("signed_pips", "size"), mean=("signed_pips", "mean"), hit=("signed_pips", lambda v: (v > 0).mean()),
                                  long_share=("signal", lambda s: (s > 0).mean()), flips=("flip", "sum")).round(3))
c = cost_summary(df)
runs = position_runs(df)
gross = float(df["signed_pips"].sum())
cost = float((runs["gross_pips"] - runs["net_spec4_pips"]).sum())
c["mean_net_costs_x2_pips_per_day"] = round((gross - 2 * cost) / len(df), 3)

with pd.option_context("display.width", 250, "display.max_columns", 40):
    print(f"\nE054 DEV FRAMA (N = {N}, {N_OLD} older + {N - N_OLD} recent, W = {W}), sign(close - FRAMA), 16:00 NY D -> 16:00 NY D+1 "
          "(pre-registered, 1 trial):")
    print(pd.Series(res).to_string())
    print("trading dates:", len(q), "valid dates:", len(fr), "test days:", len(df), "excluded:", skips)
    print("\nDescriptive:")
    for k, v in desc.items():
        print(" ", k, ":", v)
    print("\nBy year (descriptive):\n", by_year.to_string())
    print("\nDEV cost check (descriptive; swap/carry NOT included):")
    print(pd.Series(c).to_string())
print("E054 decision B67:", res["decision"])

stem = "E054_synthetic_smoke" if args.synthetic else "E054_results"
out_dir = ROOT / "backtests" / "validation_reports"
dump({"result": res, "n_trading_dates": int(len(q)), "n_valid_dates": int(len(fr)), "n_test_days": int(len(df)),
      "skips": skips, "descriptive": desc, "by_year": by_year.reset_index().to_dict(orient="records"), "cost_check": c,
      "first_test_date": str(df["date"].iloc[0]), "last_test_date": str(df["date"].iloc[-1]),
      "n_trials": 1, "blocks": ["dev"], "synthetic": args.synthetic,
      "params": {"N": N, "n_old": N_OLD, "W": W, "test_start": str(test_start)}}, out_dir / f"{stem}.json")
if not args.synthetic:
    df.to_csv(out_dir / "E054_daily.csv", index=False)
