# Bidding on noon

Source: noon Ads help centre, "Bidding" (adsupport.noon.com). Lines marked *verify in your account* come from third-party guides.

## Auction type

noon uses a **first-price auction**: when an ad wins, the advertiser pays the exact bid they set.

Consequence: CPC = bid. Every extra unit you add to a bid is paid on every click you win.

## Max CPC

```
max CPC = AOV × CVR × target ACoS
```

- AOV: average selling price per order (use the price after any noon coupon you fund).
- CVR: orders ÷ clicks, last 30 days. New product with no data: start with 5–8% and correct after ~50 clicks.
- target ACoS: below break-even ACoS (margin before ads ÷ price).

Example: AOV 199 AED, CVR 8%, target ACoS 20% → max CPC = 3.18 AED.

## Bidding modes

| Mode | What noon does | Use it for |
|---|---|---|
| Fixed | Bids exactly your bid | New manual targets, tight budgets, anything you are still measuring |
| Dynamic Down Only | Lowers the bid when a click looks less likely to convert | Proven targets you are scaling — protects ACoS |
| Dynamic Up & Down | Raises up to 2× or lowers; available on **auto targeting only** | Auto campaigns, only with base bid ≤ max CPC ÷ 2 |

## Recommended bid

noon's recommended bid is the **70th percentile** of winning bids for that target, shown with a range from the
**median** to the **90th percentile**.

How to read it:
- Recommended ≤ your max CPC → bid between the median and your max CPC.
- Median > your max CPC → you can't win profitably; skip the target or fix price / CVR first.

## Top-of-search adjustment

- Product Ads only. Range up to **900%**; noon suggests starting at **100%**.
- Effective CPC on top of search = base × (1 + adj%). With Up & Down: × 2 on top.
- Only add it when top-of-search CVR is clearly better than rest-of-search CVR. Then the cap is:
  `adj_max = (max CPC_TOS ÷ base) − 1`, where max CPC_TOS uses the top-of-search CVR.

## Ad types (*verify in your account*)

- **Product Ads** (formerly PLA) — CPC; auto targeting, or manual keyword / category / product targeting.
- **Brand Ads** — CPC; needs a registered brand.
- **Display** — CPM; bought through noon's ads team rather than self-serve.
- Typical bids are reported in the 0.5–10 range in local currency; this varies a lot by category.
