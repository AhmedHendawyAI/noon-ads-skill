# Weekly checklist

**Every week (same day):**
1. Export the target / keyword performance report for the last 14 days (7 for big spenders).
2. `python scripts/target_report.py report.csv --acos <target>` → apply SCALE / CUT BID / NEGATE.
3. Move HARVEST terms into `MANUAL – exact winners` with the bid from `bid_calculator.py`; negate them as exact in auto.
4. Add Arabic/English spelling variants for new winners and new negatives.
5. `python scripts/budget_reallocator.py campaigns.csv --acos <target>` → move budget.
6. Check price and stock: an ad on an out-of-stock or lost-buy-box offer wastes spend.

**Every month:**
- Recalculate CVR and AOV per product; re-run `bid_calculator.py` for every exact winner.
- Review top-of-search adjustments against top-of-search CVR.
- Re-check that each campaign still has one product family.

**Before a sale (Yellow Friday, White Friday, Ramadan, 11.11):**
- Lower price → lower AOV → lower max CPC. Recalculate bids for the sale price, not the list price.
- CVR usually rises during sales; raise budgets first, bids second.
