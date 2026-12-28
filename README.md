# App skills

16 skills that teach your AI agent how to build, launch and grow an indie app.

Agents are good at writing code. They are worse at knowing what to charge, why trials don't convert, or whether an idea is worth building. These skills cover that part. They draw on 162 founder interviews, and each topic skill links to the videos behind its advice.

They are plain Markdown in the open [Agent Skills](https://agentskills.io) format, so they work with any agent that supports it.

## Install

```bash
npx skills add orcus108/app-skills
```

The [installer](https://github.com/vercel-labs/skills) lets you pick the skills and the agent. To install just one:

```bash
npx skills add orcus108/app-skills --skill app-paywall-pricing
```

To install by hand, clone the repo and copy the folders you want from `skills/` into your agent's skills directory. If your app takes uploads instead, each skill is zipped in [`packages/`](packages).

## Use

Ask a normal question. Your agent picks the skill from its description.

- "Should I build this?"
- "People download my app but nobody starts a trial. Why?"
- "What should I charge?"
- "Apple rejected my app. What now?"
- "How much can I pay per install without losing money?"

Not sure what to ask? Start with [`indie-app-coach`](skills/indie-app-coach/SKILL.md). It finds the one thing holding your app back and sends you to the right skill.

## Skills

### Start
| Skill | What it does |
| --- | --- |
| [`indie-app-coach`](skills/indie-app-coach/SKILL.md) | Finds the current bottleneck and what to do this week |
| [`app-idea-validation`](skills/app-idea-validation/SKILL.md) | Tests demand before you write code |

### Build
| Skill | What it does |
| --- | --- |
| [`app-mvp-build`](skills/app-mvp-build/SKILL.md) | Cuts scope, picks a stack and plans the first version |
| [`app-design-craft`](skills/app-design-craft/SKILL.md) | Makes the app look and feel less generic |
| [`app-onboarding`](skills/app-onboarding/SKILL.md) | Designs the first run, screen by screen |
| [`app-paywall-pricing`](skills/app-paywall-pricing/SKILL.md) | Sets prices, plans and trials, and writes the paywall |

### Launch
| Skill | What it does |
| --- | --- |
| [`app-store-launch`](skills/app-store-launch/SKILL.md) | Handles the App Store listing, keywords, review and ratings |
| [`app-launch-campaign`](skills/app-launch-campaign/SKILL.md) | Plans the waitlist, emails, launch day and founding offers |

### Grow
| Skill | What it does |
| --- | --- |
| [`app-reddit-community`](skills/app-reddit-community/SKILL.md) | Finds your first users in communities, without spamming |
| [`app-short-video`](skills/app-short-video/SKILL.md) | Plans TikToks, Reels and Shorts that lead to installs |
| [`app-creator-deals`](skills/app-creator-deals/SKILL.md) | Finds, prices and briefs influencers and UGC creators |
| [`app-search-seo`](skills/app-search-seo/SKILL.md) | Brings in users from Google, YouTube and AI assistants |
| [`app-paid-ads`](skills/app-paid-ads/SKILL.md) | Checks if you are ready for ads, then plans the spend |

### Improve
| Skill | What it does |
| --- | --- |
| [`app-metrics-experiments`](skills/app-metrics-experiments/SKILL.md) | Finds funnel leaks and designs or reads A/B tests |
| [`app-user-feedback`](skills/app-user-feedback/SKILL.md) | Turns interviews, reviews and churn into what to build next |
| [`app-exit`](skills/app-exit/SKILL.md) | Helps you decide whether to keep, pause or sell |

## How they work together

`indie-app-coach` creates an `app-brief.md` in your project with your app, audience, pricing and funnel numbers. The other skills read it, so you explain your app once.

Each skill has a short `SKILL.md` with the workflow. Sources and examples sit in `references/`, and the agent opens them only when needed.

Two skills include a Python script, so the agent calculates instead of guessing. You can run them yourself, with nothing to install beyond Python 3:

```console
$ python3 skills/app-metrics-experiments/scripts/sample_size.py plan --baseline 0.06 --lift 0.25 --daily-users 80
Users needed per version: 4,391 (8,782 in total)
To detect 6.0% -> 7.5% (5% false alarm rate, 80% chance of spotting it)
Expected length: about 110 days
Too slow for a split test. Try a bolder change, or watch and interview users instead.
```

The other, [`unit_economics.py`](skills/app-paid-ads/scripts/unit_economics.py), works out the most you can pay per download.

## Where the advice comes from

The interviews are from [Starter Story](https://www.youtube.com/@starterstory), published between December 2024 and December 2026. The evidence files paraphrase them and link to the videos. The App Store rules come from Apple's own site, read in December 2026. The workflows, templates and scripts add judgement beyond the interviews.

Know the limits:

- **Survivorship bias.** Only founders who succeeded were interviewed, and they reported their own numbers. Treat tactics as experiments, not proof.
- **iOS first.** The store skill covers Apple's App Store, not Google Play. Most of the rest applies to any app.
- **Not benchmarked.** The skills have not been tested against a set of real tasks yet.

Some tactics that founders use are left out on purpose: bought followers, coordinated upvotes, fake proof and hidden prices.

## Contributing

Found something wrong or out of date? [Open an issue](https://github.com/orcus108/app-skills/issues) with a source.

This is an independent project, not affiliated with Starter Story or Apple.

## License

[MIT](LICENSE)
