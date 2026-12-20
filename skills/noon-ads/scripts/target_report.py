#!/usr/bin/env python3
"""Label noon targets / keywords: SCALE, KEEP, CUT BID, NEGATE, WAIT, and list terms to harvest.

Reads a noon target performance export (CSV/XLSX). Columns are matched by fuzzy name:
target/keyword/search term, campaign, clicks, spend/cost, orders, sales/revenue, match/targeting type.
"""
import argparse
import csv
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from common import col, load_rows, num  # noqa: E402


def decide(clicks, spend, orders, sales, acos_t, min_clicks, cpa_t):
    acos = spend / sales if sales else None
    if orders == 0:
        if clicks >= min_clicks or (cpa_t and spend >= 2 * cpa_t):
            return "NEGATE", acos
        return "WAIT", acos
    if clicks < min_clicks and orders < 2:
        return "WAIT", acos
    if acos <= acos_t * 0.75:
        return "SCALE", acos
    if acos <= acos_t:
        return "KEEP", acos
    return "CUT BID", acos


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("report")
    ap.add_argument("--acos", type=float, required=True, help="target ACoS, e.g. 0.20")
    ap.add_argument("--min-clicks", type=int, default=15)
    ap.add_argument("--aov", type=float, help="AOV, to judge zero-order targets by spend (2x target CPA)")
    ap.add_argument("--out", help="write decisions CSV here")
    a = ap.parse_args()

    rows = load_rows(a.report)
    if not rows:
        sys.exit("Empty report")
    c_t = col(rows, "search term", "keyword", "target")
    c_camp = col(rows, "campaign")
    c_clk = col(rows, "click")
    c_sp = col(rows, "spend", "cost")
    c_ord = col(rows, "order", "conversion", "unit")
    c_sal = col(rows, "sales", "revenue")
    try:
        c_m = col(rows, "match", "targeting type")
    except KeyError:
        c_m = None
    cpa_t = a.aov * a.acos if a.aov else None

    out, harvest = [], []
    for r in rows:
        clicks, spend, orders, sales = (num(r[c]) for c in (c_clk, c_sp, c_ord, c_sal))
        label, acos = decide(clicks, spend, orders, sales, a.acos, a.min_clicks, cpa_t)
        match = str(r[c_m]).lower() if c_m else ""
        rec = {
            "campaign": r[c_camp], "target": r[c_t], "match": match, "clicks": int(clicks),
            "spend": round(spend, 2), "orders": int(orders), "sales": round(sales, 2),
            "acos": f"{acos:.0%}" if acos is not None else "-", "action": label,
        }
        if acos is not None and orders > 0:
            rec["suggested_bid_change"] = f"{min(a.acos / acos - 1, 0.3):+.0%}"
        out.append(rec)
        if label in ("SCALE", "KEEP") and orders >= 2 and "exact" not in match:
            harvest.append(rec)

    order = {"NEGATE": 0, "CUT BID": 1, "SCALE": 2, "KEEP": 3, "WAIT": 4}
    out.sort(key=lambda x: (order[x["action"]], -x["spend"]))
    print(f"{'ACTION':8} {'ACoS':>5} {'CLK':>4} {'ORD':>3} {'SPEND':>8}  TARGET  [campaign]")
    for x in out:
        print(f"{x['action']:8} {x['acos']:>5} {x['clicks']:>4} {x['orders']:>3} {x['spend']:>8}  "
              f"{x['target']}  [{x['campaign']}]")
    wasted = sum(x["spend"] for x in out if x["action"] == "NEGATE")
    print(f"\nSpend on targets to negate: {wasted:.2f}")
    if harvest:
        print("\nHarvest into MANUAL - exact winners (then negate as exact in the source campaign):")
        for x in harvest:
            print(f"  + {x['target']}  ({x['orders']} orders, ACoS {x['acos']})")
    if a.out:
        keys = sorted({k for x in out for k in x})
        with open(a.out, "w", newline="", encoding="utf-8-sig") as f:
            w = csv.DictWriter(f, fieldnames=keys)
            w.writeheader()
            w.writerows(out)
        print(f"\nWrote {a.out}")


if __name__ == "__main__":
    main()
