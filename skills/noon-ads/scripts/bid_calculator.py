#!/usr/bin/env python3
"""First-price bid calculator for noon Ads.

max CPC = AOV x CVR x target ACoS. On noon you pay your bid, so the base bid must leave room for
Dynamic Up & Down (up to 2x) and any top-of-search adjustment.
"""
import argparse


def calc(price, cvr, acos, mode="fixed", tos=0.0):
    max_cpc = price * cvr * acos
    mult = 2.0 if mode == "updown" else 1.0
    base = max_cpc / mult
    eff_rest = base * mult
    eff_tos = base * (1 + tos / 100.0) * mult
    base_with_tos = max_cpc / (mult * (1 + tos / 100.0)) if tos else base
    return {
        "max_cpc": max_cpc,
        "safe_base_bid": base_with_tos,
        "effective_cpc_rest": base_with_tos * mult,
        "effective_cpc_top": base_with_tos * (1 + tos / 100.0) * mult,
        "break_even_clicks_per_order": 1 / cvr if cvr else float("inf"),
        "naive_base": base,
        "naive_eff_tos": eff_tos,
        "naive_eff_rest": eff_rest,
    }


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--price", type=float, required=True, help="AOV / selling price per order")
    ap.add_argument("--cvr", type=float, required=True, help="conversion rate, e.g. 0.08")
    ap.add_argument("--acos", type=float, required=True, help="target ACoS, e.g. 0.20")
    ap.add_argument("--mode", choices=["fixed", "down", "updown"], default="fixed")
    ap.add_argument("--tos", type=float, default=0.0, help="top-of-search adjustment in %% (0-900)")
    ap.add_argument("--recommended", type=float, help="noon's recommended bid, to compare")
    a = ap.parse_args()
    if not 0 <= a.tos <= 900:
        ap.error("--tos must be between 0 and 900")

    r = calc(a.price, a.cvr, a.acos, a.mode, a.tos)
    print(f"Max CPC (break-even at target ACoS): {r['max_cpc']:.2f}")
    print(f"Safe base bid ({a.mode}{', TOS +%g%%' % a.tos if a.tos else ''}): {r['safe_base_bid']:.2f}")
    print(f"Worst-case CPC rest of search:       {r['effective_cpc_rest']:.2f}")
    if a.tos:
        print(f"Worst-case CPC top of search:        {r['effective_cpc_top']:.2f}")
        if r["naive_eff_tos"] > r["max_cpc"] + 1e-9:
            print(f"! Keeping base {r['naive_base']:.2f} with +{a.tos:g}% would pay up to "
                  f"{r['naive_eff_tos']:.2f} per click on top of search.")
    print(f"Clicks per order at this CVR:        {r['break_even_clicks_per_order']:.1f}")
    if a.recommended is not None:
        if a.recommended > r["max_cpc"]:
            print(f"! noon recommends {a.recommended:.2f} > max CPC {r['max_cpc']:.2f}: "
                  "not profitable at this price/CVR. Skip the target or improve the listing first.")
        else:
            print(f"noon recommended {a.recommended:.2f} fits under your max CPC.")


if __name__ == "__main__":
    main()
