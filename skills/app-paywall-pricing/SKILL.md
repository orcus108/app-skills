---
name: app-paywall-pricing
description: Sets an app's price, plans, trial and paywall, writes the paywall screen, and plans pricing tests. Use this whenever someone asks what to charge, whether to use a hard or soft paywall, subscription versus one-time or lifetime pricing, free trial length, why nobody is paying, how to raise revenue per user, or wants paywall copy or a paywall review.
---

# App paywall and pricing

Pricing is a decision about who the app is for and how it grows. Pick a sensible starting point, then test, because founders are poor at guessing what people will pay.

Read `app-brief.md` if it exists. `references/evidence.md` has real price points and test results.

## 1. Choose the model

Start from how the app is used and how people find it.

| Situation | Start with |
| --- | --- |
| Ongoing value, used weekly or more | Subscription, yearly plan as the main offer |
| A utility or tool people use occasionally | One-time purchase, or subscription plus a lifetime option |
| Each use costs real money, such as AI calls | Subscription with fair limits, or credits |
| Used once or for a short period | One-time or fixed-term pass |

Apple requires subscriptions to provide ongoing value (guideline 3.1.2(a)). If the value is finished in a day, do not charge every month for it.

## 2. Choose how hard the paywall is

| Paywall | Fits when | Trade-off |
| --- | --- | --- |
| Hard, no trial | Paid ads are the main channel and cash must return fast | Kills word of mouth |
| Hard, with trial | The value is clear but needs trying | Trial users who forget to cancel become refunds |
| Soft or free tier | Growth depends on sharing, community or habit | Slower revenue |
| Try first, pay to keep | The output impresses immediately | Needs a strong first result |

Online advice says "always hard paywall". That suits ad-driven apps, not every app.

## 3. Set the first price

1. List what five to eight close competitors charge, with today's date.
2. Work out the cost to serve one active user, then the store's fee.
3. Place the yearly plan. In the evidence set, most consumer apps charge about $30–50 a year.
4. Add one shorter plan so the yearly one looks sensible. Show the real monthly equivalent.
5. Keep it to two or three choices.
6. Set prices by country, not by currency conversion. A US price can be far too high in India or Brazil.

If nobody ever says it is expensive, it is probably too cheap.

## 4. Write the paywall

Place it straight after the user has felt the value. Include, in this order:

1. **Headline:** their goal in their words.
2. **Three benefits** at most, as outcomes.
3. **Honest proof:** real rating, real numbers, real quotes used with permission.
4. **Plans,** yearly preselected, with the full billed amount easy to see.
5. **Trial terms** in plain words: when it ends, what is charged, how to cancel.
6. **Button** that says what happens.
7. **Close, restore, terms and privacy** links, all visible.

Apple expects you to state clearly what people get for the price before they subscribe (3.1.2(c)). Hidden close buttons, fake countdowns and unclear prices risk rejection and refunds. An app that relies on people forgetting to cancel is not healthy.

## 5. Test in this order

1. Price and plan mix
2. Where the paywall appears
3. Trial against no trial, or trial on yearly only
4. What happens on close: a genuinely lower offer, or a no-commitment trial
5. Headline and layout

Judge by **revenue per download after refunds**, over long enough to see trials convert. A higher trial rate with fewer payments is a loss. For sample sizes, use `app-metrics-experiments`.

## 6. Know the money

Calculate monthly and yearly customers separately. Blended averages can hide a plan that loses money. `app-paid-ads` includes a calculator script for this.

- **Store fee:** 15% in Apple's Small Business Program for developers up to $1M a year in proceeds, but you must enrol. The standard rate applies above that. Check current terms.
- **Tax** is taken in many countries, so take-home varies.
- **Payouts are delayed.** Plan cash before spending on ads.

## Lifetime offers

Useful at launch for cash and committed testers; see `app-launch-campaign`. Set a limit, and avoid them where each user costs you AI fees forever.

## Output

Give the recommended model, exact plans and prices, paywall placement, complete paywall copy, the first two tests with what would count as a win, and the assumptions that could be wrong. State clearly which numbers are estimates.

This is general guidance rather than tax or legal advice.
