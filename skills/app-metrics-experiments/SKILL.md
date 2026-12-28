---
name: app-metrics-experiments
description: Sets up app analytics, finds the leak in the funnel, improves activation and retention, and designs or reads A/B tests with a sample-size script. Use this whenever someone asks what to track, shares funnel, retention or churn numbers, wants to run or interpret an A/B test, asks if a result is significant, or says users try the app and leave.
---

# App metrics and experiments

Measure enough to know which step is failing, fix that step, and check the fix worked. Most changes do nothing, so the skill is choosing well and stopping early on what does not matter.

Read `app-brief.md` if it exists.

## 1. Define the numbers that matter

- **Activation:** the first real success, as one event ("logged a workout", "saved a first item"). If it moves, retention usually follows.
- **Retention:** the share who return on day 1, 7 and 30, or weekly for apps not meant for daily use.
- **Revenue per download,** after fees and refunds.

Downloads and total users feel good and guide nothing.

## 2. Track events

Start with around 15 events, not 150:

`app_open`, `onboarding_step_viewed` (with step name), `onboarding_completed`, `permission_result`, `activation`, `core_action`, `paywall_viewed` (with location), `trial_started`, `purchase`, `purchase_failed`, `paywall_closed`, `share`, `rating_prompt_shown`, `notification_opened`, `error_shown`.

Track the earliest steps in most detail, because most people are lost there. Name events consistently, add app version and source, and never send personal content or health details as properties. Match the privacy labels and consent to what you collect.

Test each event yourself, then compare purchase counts with the store's own figures.

## 3. Find the leak

1. Lay out the funnel with counts and rates for one recent period.
2. Compare each step with its own past and with new against old versions. Outside benchmarks are only rough.
3. Pick the step where a realistic improvement gains the most users or revenue.
4. Ask why. Watch five recordings or real people, and talk to users. Data shows where; people explain why. See `app-user-feedback`.

| Leak | Usual first move |
| --- | --- |
| Onboarding | Cut or reorder screens; see `app-onboarding` |
| Activation | Do the first action during onboarding |
| Day 1 | A stronger first session and one well-timed reminder |
| Day 7 to 30 | A reason to return, not more notifications |
| Trial to paid | Product value during the trial |
| Renewal | Ask leavers; check failed payments too |

## 4. Bring people back

Earn it with something new or useful each time: progress, a result that changes, a routine, a person waiting. Then support it with reminders the user chose, widgets, and streaks that forgive a missed day.

Avoid guilt, endless badges and alerts without content. If the need only occurs occasionally, accept lower retention and price for it.

## 5. Experiment

Write this before starting:

```
Problem (with number):
We believe [change] will [effect] because [evidence]:
Main measure, and one that must not get worse:
Smallest gain worth having:
Users needed per version, and expected days:
Decision rule:
```

Check that a split test is even possible:

```bash
python3 scripts/sample_size.py plan --baseline 0.06 --lift 0.25 --daily-users 80
python3 scripts/sample_size.py read --a-users 1500 --a-conversions 90 --b-users 1500 --b-conversions 120
```

- **If it needs more than about eight weeks, do not split test.** Make a bold change, compare before and after, and talk to users. Say that this is weaker evidence.
- Run at least two full weeks, so weekdays and weekends are covered.
- Do not stop the moment it looks good. Early leads often vanish.
- Change one idea at a time, at places many users pass: onboarding, paywall, main action screen.
- For trial tests, wait until trials have ended before judging.
- Record losers too. An "it made no difference" result tells you to work elsewhere.

## Output

For a diagnosis: the funnel table, the one leak to fix, the likely reason with confidence level, and the next experiment. For a test result: ship, drop or keep running, with the range of likely effect in plain words. Never claim significance without running the numbers.

Read `references/evidence.md` for examples.
