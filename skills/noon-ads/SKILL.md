---
name: noon-ads
description: Run and optimize noon Ads (noon.com, UAE / KSA / Egypt) for marketplace sellers — first-price bid math, bidding-mode choice, top-of-search adjustments, harvesting and negating targets from the target performance report, and weekly budget moves. Use when the user mentions noon Ads, noon Product Ads, noon sponsored products, noon ACoS/ROAS, or uploads a noon ads report.
---

# noon Ads (MENA)

A working playbook for sellers advertising on noon.com in the UAE, Saudi Arabia and Egypt.
It packages what matters on noon specifically — mainly that **noon runs a first-price auction**,
so the habits sellers bring from Amazon (bid high, pay less) cost money here.

## When to use

- Setting up or restructuring noon Product Ads / Brand Ads campaigns
- Choosing bids, bidding mode, or a top-of-search adjustment
- Reading a noon target / keyword performance export and deciding what to scale, cut or negate
- Weekly budget reallocation across campaigns

## The one rule that changes everything: first-price

On noon, **when you win, you pay the bid you set** (see `references/bidding.md`).
There is no second-price discount. So:

- Your bid *is* your CPC. Set it from economics, never "high to win and hope".
- Max profitable CPC = **AOV × conversion rate × target ACoS**.
- In **Dynamic Up & Down** mode noon may raise the bid up to **2×**, so the base bid must be ≤ half your max CPC.
- A **top-of-search adjustment** multiplies the bid again (up to +900%). Effective CPC = base × (1 + adj) [× 2 if Up & Down].

Always run `scripts/bid_calculator.py` before setting or raising a bid.

## Workflow

1. **Collect inputs** — ask for: marketplace (AE / SA / EG), currency, product price (AOV), margin before ads,
   conversion rate (or orders ÷ clicks from the last 30 days), and target ACoS. If the user has no target ACoS,
   derive break-even ACoS = margin before ads ÷ price, and start at 60–70% of it.
2. **Structure** — follow `references/campaign-structure.md`: one auto discovery campaign, manual exact
   campaigns for proven terms, a product/competitor targeting campaign, Brand Ads only with a registered brand.
3. **Bid** — run `bid_calculator.py`; choose mode per `references/bidding.md` (Fixed for new manual targets,
   Down Only for scaling proven ones, Up & Down only in auto campaigns with headroom).
4. **Weekly review** — export the target performance report and run `scripts/target_report.py`.
   It labels each target **SCALE / KEEP / CUT BID / NEGATE / WAIT** and lists terms to harvest into exact.
5. **Budget** — run `scripts/budget_reallocator.py` on the campaign export to move budget from
   campaigns above target ACoS to campaigns below it that ran out of budget.
6. **Arabic + English** — every harvested winner gets its counterpart language checked
   (see `references/arabic-keywords.md`). Negatives must cover both spellings.

Follow `references/weekly-checklist.md` for the full cadence.

## Scripts

All scripts read CSV or XLSX, find columns by fuzzy header names (English exports), and print a table plus
an optional CSV (`--out`). Currency symbols (AED, SAR, EGP) are stripped automatically.

| Script | Does |
|---|---|
| `bid_calculator.py --price 199 --cvr 0.08 --acos 0.20 [--mode updown] [--tos 100]` | Max CPC, safe base bid, effective CPC per mode / top-of-search |
| `target_report.py report.csv --acos 0.20 [--min-clicks 15]` | Scale / cut / negate decisions and harvest list |
| `budget_reallocator.py campaigns.csv --acos 0.20` | Budget moves between campaigns |

Run any script with `--help` for its options. Examples live in `examples/`.

## Guardrails

- Never recommend a bid above max CPC "to get impressions" — on first-price it is a guaranteed loss per click.
- Treat noon's **recommended bid** as market data (70th percentile of winning bids), not as advice.
  If it is above your max CPC, the target is not profitable for this product at this price — say so.
- Don't judge a target on fewer than ~15 clicks or 7 days, unless spend already exceeds 2× the target CPA.
- Facts marked "verify in your account" in the references come from third-party guides, not noon's help centre.
  Ask the user to confirm them against their own dashboard before acting on them.
- Don't invent report columns. If a needed column is missing, ask for the export or a screenshot.
