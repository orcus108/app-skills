# App skills

Sixteen skills that help Claude work on an indie app, from finding an idea to selling it. Each has a workflow and an evidence file with links to the interviews behind it.

## The skills

| Stage | Skill | Use it for |
| --- | --- | --- |
| Start here | `indie-app-coach` | Finding what is holding the app back, and which skill to use |
| Idea | `app-idea-validation` | Finding and testing ideas before building |
| Build | `app-mvp-build` | Scope, stack and building with AI tools |
| Build | `app-design-craft` | Look, feel and shareable moments |
| Convert | `app-onboarding` | First launch, screen by screen |
| Convert | `app-paywall-pricing` | Prices, plans, trials and paywall copy |
| Release | `app-store-launch` | Store listing, keywords, App Review and ratings |
| Release | `app-launch-campaign` | Waitlist, emails, launch day and founding offers |
| Grow | `app-short-video` | TikTok, Reels and Shorts |
| Grow | `app-creator-deals` | Influencers and UGC creators |
| Grow | `app-paid-ads` | Ad readiness, budgets and campaigns |
| Grow | `app-reddit-community` | First users from communities |
| Grow | `app-search-seo` | Google, YouTube search and AI assistants |
| Improve | `app-metrics-experiments` | Tracking, retention and A/B tests |
| Improve | `app-user-feedback` | Interviews, reviews and what to build next |
| Later | `app-exit` | One app or many, and selling |

## Install

**Claude Code, for every project:**

```bash
git clone https://github.com/orcus108/app-skills.git
cd app-skills
mkdir -p ~/.claude/skills && cp -R skills/* ~/.claude/skills/
```

**Claude Code, for one project:** copy the folders into `.claude/skills/` inside that project.

**Claude app:** upload the files in `packages/` one at a time where you manage skills. Start with `indie-app-coach` and whichever one you need today.

## Use

Ask normally, for example "why do people download my app but not start a trial?". Claude picks the skill. You can also name one.

The skills share a file called `app-brief.md` in your project. `indie-app-coach` creates it, and the others read it so you do not repeat yourself.

Two scripts run on plain Python 3:

```bash
python3 skills/app-paid-ads/scripts/unit_economics.py --help
python3 skills/app-metrics-experiments/scripts/sample_size.py --help
```

## Where this comes from

- **Interviews:** 162 full videos from the [Starter Story channel](https://www.youtube.com/@starterstory), 29 December 2024 to 27 December 2026. The evidence files paraphrase and link to them. Transcripts are not included, because they belong to the channel.
- **Apple's rules:** read from Apple's site in December 2026. They change, so check them.
- **Added judgement:** the workflows, templates, scripts and warnings go beyond the interviews. Each evidence file shows what founders actually said.

## Limits

- Founders reported their own numbers, captions can mishear them, and only successful people were interviewed.
- Some popular tactics are deliberately rejected, such as buying followers, coordinated upvotes, asking only happy users for ratings, and copying another app's screens.
- The skills have not been tested against a set of real tasks yet. Edit them as you learn what works for your apps.

This is an independent project, not affiliated with Starter Story or Apple.
