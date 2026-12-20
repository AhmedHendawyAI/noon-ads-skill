#!/usr/bin/env python3
"""Suggest budget moves between noon campaigns.

Takes budget from campaigns above target ACoS and gives it to campaigns under target that
spent most of their budget (budget-limited). Reads a campaign export (CSV/XLSX) with
campaign, daily budget, spend, sales columns; --days is the length of the export period.
"""
import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from common import col, load_rows, num  # noqa: E402


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("report")
    ap.add_argument("--acos", type=float, required=True)
    ap.add_argument("--days", type=int, default=14)
    ap.add_argument("--cut", type=float, default=0.25, help="share of budget to take from losers")
    ap.add_argument("--limited", type=float, default=0.85, help="spend/budget ratio that counts as limited")
    a = ap.parse_args()

    rows = load_rows(a.report)
    c_n, c_b = col(rows, "campaign"), col(rows, "budget")
    c_s, c_r = col(rows, "spend", "cost"), col(rows, "sales", "revenue")

    donors, takers, plan = [], [], []
    for r in rows:
        budget, spend, sales = num(r[c_b]), num(r[c_s]), num(r[c_r])
        acos = spend / sales if sales else float("inf")
        use = spend / (budget * a.days) if budget else 0
        item = {"name": r[c_n], "budget": budget, "acos": acos, "use": use}
        if acos > a.acos:
            donors.append(item)
        elif use >= a.limited:
            takers.append(item)
        plan.append(item)

    pool = sum(d["budget"] * a.cut for d in donors)
    weight = sum((a.acos / t["acos"]) if t["acos"] else 1 for t in takers)
    print(f"{'CAMPAIGN':40} {'ACoS':>6} {'USE':>5} {'BUDGET':>8} {'NEW':>8}")
    for p in plan:
        new = p["budget"]
        if p in donors:
            new = p["budget"] * (1 - a.cut)
        elif p in takers and weight:
            share = ((a.acos / p["acos"]) if p["acos"] else 1) / weight
            new = p["budget"] + pool * share
        acos_s = "inf" if p["acos"] == float("inf") else f"{p['acos']:.0%}"
        print(f"{str(p['name'])[:40]:40} {acos_s:>6} {p['use']:>5.0%} {p['budget']:>8.2f} {new:>8.2f}")
    print(f"\nMoved {pool:.2f}/day from {len(donors)} campaign(s) above {a.acos:.0%} ACoS "
          f"to {len(takers)} budget-limited campaign(s).")
    if donors and not takers:
        print("No budget-limited winners: cut the losers and keep the savings, don't force spend.")


if __name__ == "__main__":
    main()
