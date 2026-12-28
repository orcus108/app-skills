---
name: app-paid-ads
description: Decides whether an app is ready for paid ads, then plans and reads campaigns on TikTok, Meta, Apple Search Ads and Google, with unit economics worked out by script. Use this whenever someone mentions running ads, CAC, CPI, CPA, ROAS, LTV, ad budgets or scaling spend for an app, asks how much they can afford to pay per download, or has ads that lose money.
---

# Paid ads for apps

Ads multiply what already exists. If the funnel converts and the maths works, they scale it. If not, they lose money faster.

Read `app-brief.md` if it exists. Ad platforms change often, so check their current help pages for setup steps.

## 1. Decide if it is time

- [ ] The app converts. A reference point from one founder is 10% download to trial
- [ ] Revenue per download is known, using real data
- [ ] At least one video or keyword already works unpaid
- [ ] Purchases, not just installs, are tracked back to the platform
- [ ] There is money the founder can afford to lose while learning

If two or more are missing, say "not yet" and name the first thing to fix. A tiny test to learn is fine if it is labelled that way.

**Never recommend borrowing to fund ads.** Store payouts arrive weeks later, and a campaign can stop working overnight.

## 2. Do the maths

Run the script instead of estimating:

```bash
python3 scripts/unit_economics.py --price 39.99 --paid-rate 0.05 --store-fee 0.15 \
  --refund-rate 0.05 --renewals 0.3 --target-margin 0.3
```

It returns revenue per download, the most you can pay per download, and break-even. Add `--downloads-per-1000-views 2` for a ceiling on creator pay, and `--cpi 1.20` to check a live campaign.

Be conservative: use first-year revenue only until renewals have actually happened. Calculate each plan separately.

## 3. Choose the platform

| Platform | Suits | Note |
| --- | --- | --- |
| TikTok | Visual apps, younger users | Ads must look like normal posts |
| Meta | Broader and older audiences | Strong at finding buyers once it has data |
| Apple Search Ads | People searching the store now | Begin with exact phrases |
| Google app campaigns | Android | Needs many image, text and video assets |

Start with one. A cheaper country, language or Android can supply learning data at lower cost, though results may not carry over to your main market.

## 4. Launch

1. Use creative that already did well unpaid. Prepare at least six different videos.
2. Optimise for trial or purchase. If volume is too low for the platform to learn, step up to installs temporarily.
3. Set a daily budget you can hold for a week. Founders cite around $50 a day on TikTok, and about ten times the target cost per result on Google.
4. Leave it alone during the learning period, usually about a week.
5. Write down in advance when you will stop: for example, twice the target cost with no purchase.

## 5. Run

- Check daily, change rarely. Raise budgets by no more than about 20% every few days.
- Stop losers, and make variations of winners: new hook, same body.
- Add new creative every week. Every ad wears out.
- Compare platform reports with actual store revenue. Platforms may over-credit themselves.
- Judge on profit after ad spend, store fees and refunds, not return on ad spend alone.

## Diagnose

| Symptom | Look at |
| --- | --- |
| Expensive views | Hook, or audience too narrow |
| Clicks, few installs | Store page |
| Installs, few trials | Onboarding, or optimising for the wrong event |
| Trials, few payments | Product, trial reminders, wrong audience |
| Was profitable, now is not | Worn-out creative, or budget raised too quickly |

## Output

Lead with ready or not ready and the reason. Then the calculation with its assumptions, one platform, a two-week plan with budget and stop rules, and the creative list. Do not start campaigns, spend money or change budgets without the user's explicit approval of the amount.

Read `references/evidence.md` for figures founders shared.
