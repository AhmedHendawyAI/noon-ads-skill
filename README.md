<div align="center">

<img src="assets/social-preview.png" alt="noon Ads MENA - Claude Skill" width="100%">

# 🟡 noon Ads MENA — Claude Skill

**Turn Claude into a noon Ads manager for noon.com — UAE · KSA · Egypt**

[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
![Claude Skill](https://img.shields.io/badge/Claude-Skill-d97757)
![Markets](https://img.shields.io/badge/markets-AE%20%7C%20SA%20%7C%20EG-yellow)
![Arabic + English](https://img.shields.io/badge/keywords-Arabic%20%2B%20English-orange)

[العربية](README.ar.md) · [Install](#-install) · [What it does](#-what-it-does) · [Scripts](#-scripts)

</div>

---

noon runs a **first-price auction**: when you win, you pay exactly what you bid.
Sellers coming from Amazon bid "high to win" and overpay on every click. Add Dynamic Up & Down
(up to 2×) and a top-of-search adjustment (up to +900%) and a 2 AED bid can quietly become 12 AED.
This skill makes Claude do the bid math first, then run the weekly harvest-and-negate routine in Arabic and English.

## ⚡ What it does

| Ask Claude… | It will… |
|---|---|
| "What should I bid on noon for this product?" | Compute max CPC = AOV × CVR × target ACoS and the safe base bid for your mode and top-of-search setting |
| "noon recommends 4.5 AED — should I take it?" | Compare it with your max CPC and tell you if the target can ever be profitable |
| "Clean my noon targets" + export | Label every target **SCALE / KEEP / CUT BID / NEGATE / WAIT** and list terms to harvest into exact |
| "Move my budgets" + campaign export | Shift budget from campaigns above target ACoS to budget-limited winners |
| "Set up noon ads for a new product" | Build the auto / exact / broad / competitor structure with naming and negatives |

## 📦 Install

**Claude Code (plugin):**
```
/plugin marketplace add AhmedHendawyAI/noon-ads-skill
/plugin install noon-ads@noon-ads
```

**Claude.ai / Claude Desktop:** download `skills/noon-ads` as a zip and upload it under Settings → Capabilities → Skills.

**Manual:** copy `skills/noon-ads` into `~/.claude/skills/`.

## 🧮 Scripts

Python 3, no dependencies (`openpyxl` only for .xlsx).

```bash
# Bid math
python skills/noon-ads/scripts/bid_calculator.py --price 199 --cvr 0.08 --acos 0.20 --mode updown --tos 100 --recommended 4.5

# Weekly target review
python skills/noon-ads/scripts/target_report.py examples/targets_sample.csv --acos 0.20 --aov 199 --out decisions.csv

# Budget moves
python skills/noon-ads/scripts/budget_reallocator.py examples/campaigns_sample.csv --acos 0.20 --days 14
```

Sample output of the bid calculator:
```
Max CPC (break-even at target ACoS): 3.18
Safe base bid (updown, TOS +100%): 0.80
! Keeping base 1.59 with +100% would pay up to 6.37 per click on top of search.
! noon recommends 4.50 > max CPC 3.18: not profitable at this price/CVR.
```

## 📚 What's inside

```
skills/noon-ads/
├── SKILL.md                     # the playbook Claude follows
├── references/
│   ├── bidding.md               # first-price auction, modes, recommended bid, top of search
│   ├── campaign-structure.md    # auto / exact / broad / competitor layout
│   ├── arabic-keywords.md       # spelling variants, Gulf vs Egyptian words, negatives
│   └── weekly-checklist.md      # weekly, monthly and pre-sale routine
└── scripts/                     # bid_calculator, target_report, budget_reallocator
```

## ⚠️ Notes

- Bidding facts come from noon's Ads help centre. Ad-type details are marked *verify in your account* where they come from third-party guides.
- Report column names differ between exports; the scripts match them loosely. Open an issue with your header row if one isn't found.
- Not affiliated with noon. "noon" is a trademark of its owner.

## 🤝 Related

- [amazon-ads-mena-skill](https://github.com/AhmedHendawyAI/amazon-ads-mena-skill) — the same approach for amazon.eg / .sa / .ae

---

Made by [Ahmed Adly Hendawy](https://dimadstudio.com/ahmed-hendawy/) · DIMA Digital Studio · MIT License
