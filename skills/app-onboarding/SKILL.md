---
name: app-onboarding
description: Designs, writes, reviews or fixes an app's onboarding and first-run experience, screen by screen, including personalisation questions, permission requests, the first success moment and the hand-off to the paywall. Use this whenever someone mentions onboarding, first launch, welcome screens, sign-up flow, activation, or says people download the app but do not start using it, start a trial or come back.
---

# App onboarding

Onboarding should make a person feel the app working for them. It is the shortest path to the first real success, not a tour of features.

Many users never get past it, so give it as much care as the product. Read `app-brief.md` if it exists.

## 1. Agree on three things

1. **The first success:** the exact moment a new user thinks "oh, nice". Name the screen and the action.
2. **Why people arrive:** curious browser, someone with a goal, or someone in a hurry.
3. **What the app truly needs** to deliver that success: which answers, which permissions.

If the founder cannot name the first success, settle that before designing any screens.

## 2. Pick the shape

| Shape | Use when | Typical length |
| --- | --- | --- |
| **Straight in** | People need it now, or the app explains itself | 0–3 screens |
| **Do it once** | The core action is quick and satisfying | 3–7 screens, including the real action |
| **Personal plan** | Self-improvement or health, where answers change the result | 8–20 short screens |

Length matters less than whether each screen earns its place. For every screen ask: *does it deliver value, or change what comes next?* If neither, cut it.

## 3. Build the sequence

Adapt this to the shape. It is a starting order assembled from many apps, not a formula.

1. **Outcome.** One line about the result, one button.
2. **Questions that matter.** Two to five to begin with. Each answer must visibly change something.
3. **The real action.** Let them do the thing, with a satisfying response.
4. **Their result.** Something specific to them, built from what they said.
5. **A small commitment.** A goal, a time, a first item saved.
6. **Paywall,** if there is one, using their own goal in the wording. See `app-paywall-pricing`.
7. **A ready app.** Land them somewhere already set up. Never an empty screen.

### Rules that prevent common failures

- **Permissions:** ask when the reason is obvious from what the user just did, and explain the benefit first. The app should still work if they decline.
- **Accounts:** delay them until there is something to save. Apple's guideline 5.1.1(v) expects no login where accounts are not significant.
- **Skip:** let people leave tutorials. Never trap them.
- **Ratings:** ask only after a genuine success, using Apple's own prompt. See `app-store-launch`.
- **Claims:** any statistic, chart or testimonial must be real. Invented proof breaks trust and Apple's rules.

### Pressure to avoid

Some founders recommend fear of missing out, dragging people through long flows so they feel invested, or hiding a finished result until they pay without warning. Leave these out. They raise refunds and poor reviews. Honest alternatives work: show part of the result, say plainly what paying unlocks, and make the price clear.

## 4. Write the screens

Deliver a table the user can build from:

| # | Purpose | Headline and body | User action | What it changes | Event name |
| --- | --- | --- | --- | --- | --- |

Write the actual words. Headlines under eight words, body under twenty, buttons that say what happens. Then add notes on motion, haptics, and what appears if a permission is refused.

If the session has design or code tools and the user wants it, build the flow.

## 5. Measure and improve

Track an event on every screen, plus the first success, paywall view, trial start and purchase. Then read the gaps:

| What you see | Likely cause | Try |
| --- | --- | --- |
| Drop on one screen | It asks too much or feels irrelevant | Cut, reword or move it |
| Finish onboarding, no first success | The product starts too cold | Move the action into onboarding |
| First success, no trial | Value or price is unclear | Work on the paywall |
| Trials start, few pay | The promise beats the product | Fix the product, not the flow |

One founder's bar before paying for ads is a 10% download-to-trial rate. Use it as a reference point, not a target for every category.

Change one meaningful thing at a time. With few users, watch five people go through it instead of running a split test; see `app-metrics-experiments`.

## Reviewing an existing flow

Go through it as a new user and give: the time and taps to first success, screens to cut, the biggest drop and probable reason, and a rewritten version of the weakest three screens. Lead with the single most important fix.

Read `references/evidence.md` for cases and figures to support a choice.
