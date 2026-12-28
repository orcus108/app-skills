---
name: app-mvp-build
description: Scopes and plans the first version of an app so it ships in days or weeks, including what to cut, which stack to pick and how to build it well with AI coding tools. Use this whenever someone is starting to build an app, asks about MVP scope, feature lists, tech stack, "how do I build this with Claude Code or Cursor", has been building for months without launching, or keeps adding features before release.
---

# App MVP build

The first version exists to learn whether strangers get value and will pay. Everything that does not help answer that can wait.

Read `app-brief.md` if it exists. If demand has not been tested, say so and suggest `app-idea-validation` first; building is the more expensive way to find out.

## 1. Cut the scope

Write one sentence: "**[Person]** opens the app to **[core action]** and gets **[result]**." Then sort every proposed feature:

- **Now:** the sentence fails without it.
- **After 10 paying users:** useful, but the sentence still works.
- **Only if users ask:** everything else.

Expect three to five screens plus onboarding and a paywall. Defaults that usually hold:

- **Make it work for one person alone.** If value depends on friends joining, you must market to two people at once.
- **Skip accounts unless the product needs them.** Apple's guideline 5.1.1(v) says apps without significant account features should work without a login. If you do offer accounts, you must also offer in-app account deletion.
- **Use Apple's built-in components** until the core is proven, then spend design effort where users linger.

## 2. Set a deadline

Agree a ship date, normally one to four weeks away, and cut features to fit it. If something cannot be reduced to a version that ships within a month or so, question the idea's shape.

App Review can take far longer than expected, so submit an early build as soon as the core works. See `app-store-launch`.

## 3. Choose the stack

Prefer what the founder already knows. Otherwise:

| Need | Sensible default |
| --- | --- |
| iPhone only, deep system features | Swift and SwiftUI |
| iPhone and Android together | React Native with Expo, or Flutter |
| Backend | None if on-device storage is enough; otherwise Firebase or Supabase |
| Subscriptions | RevenueCat or StoreKit 2 |
| Paywall tests | Superwall, or RevenueCat's own paywalls |
| Analytics | PostHog or Mixpanel |
| Crash reports | Sentry |

Fees and free tiers change, so check current pricing before recommending on cost. For AI features, estimate cost per active user before setting a price.

## 4. Build with AI tools

1. **Gather references.** Screenshots of real apps with similar flows, plus a rough wireframe. Agents do much better with a picture of the target.
2. **Define the data first.** Write the main objects with example JSON. It removes guesswork that otherwise spreads through the code.
3. **Write a short spec** listing screens, states (empty, loading, error) and what is out of scope.
4. **Build in thin slices**: core action, storage, result screen, onboarding, paywall. Run the app after each.
5. **Keep requests small.** One behaviour per request, and commit when it works.
6. **Add analytics and crash reporting before launch**, not after. Without them the first users teach you nothing.
7. **Review anything touching money, personal data or keys yourself.** Keep secrets out of the app bundle and call AI providers through a server.

## 5. Ready to ship?

- [ ] A new user reaches the result without help
- [ ] It works offline, on poor signal, or says clearly why not
- [ ] Purchases, restore and cancellation paths are tested
- [ ] Onboarding steps, core action and purchase are tracked
- [ ] Privacy details are accurate, and any data sent to third-party AI is disclosed with permission (Apple 5.1.2(i))
- [ ] There is a visible way to contact support

## Output

Produce: the one-sentence purpose, the three feature lists, the screen list, the stack with one-line reasons, a dated plan, and the first task to start now. If you are in a coding environment and the user wants it built, begin with the core action rather than stopping at the plan.

Read `references/evidence.md` for build times and examples.
