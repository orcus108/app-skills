---
name: app-user-feedback
description: Collects and makes sense of what app users say, including interview scripts, churn conversations, support replies, review analysis and deciding which requests to build. Use this whenever someone wants to talk to users, has a pile of reviews, support emails, survey answers or feature requests, asks why people cancel, or is unsure what to build next.
---

# App user feedback

Users are reliable about their problems and unreliable about solutions. Collect what happened, find the pattern, then decide.

Read `app-brief.md` if it exists.

## Choose the source

| Question | Best source |
| --- | --- |
| Why do people leave? | Short talks with people who cancelled or never paid |
| Where do they get stuck? | Watching someone use the app without helping |
| What should we build next? | Support messages and interviews, grouped by problem |
| How do people describe us? | Reviews, for store and marketing wording |
| Is this widespread? | Analytics; see `app-metrics-experiments` |

Paying users give sharper feedback than free ones. Friends give the kindest and least useful.

## Interviews

Five conversations of 15 minutes with the right people beat a survey of hundreds. Invite personally, say how long it takes, and offer a small thank-you.

**Everyone:**
- "What was going on in your life when you downloaded this?"
- "Walk me through the last time you used it."
- "What did you use before? What do you still use alongside it?"

**People who left:**
- "What were you hoping it would do?"
- "Tell me about the moment you stopped."
- "What are you doing instead now?"

**Devoted users:**
- "What would you miss if it vanished tomorrow?"
- "Who have you told, and what did you say?"

Listen more than you talk. Ask "can you give me an example?" often. Do not defend, pitch or ask whether they like an idea.

## Watching

Give one realistic task and stay quiet. Note hesitation, backtracking and words they misread. Do not explain, because future users will not have you beside them.

## Making sense of a pile

1. Read a sample yourself first. Do not summarise what you have not read.
2. Tag every item: problem, user type, stage, severity, and one short exact phrase.
3. Group by **problem**, not by requested feature.
4. Count people, not messages. One loud user is one.
5. Separate paying, free and departed users. They often disagree.
6. Keep unusual but serious items, such as lost data, billing or safety, apart from the count. They come first regardless.

Remove names and contact details before sharing or pasting feedback elsewhere.

## Deciding

Score each problem for reach, pain, fit with the app's one job, and effort. Then sort into **fix now**, **test**, **watch** and **no**.

- Something raised once and never again was probably not important.
- When asked for a feature, find the need beneath it. A smaller change often solves it.
- Say no to ideas that pull the app towards a different user, even good ones.
- Prefer simplifying what exists over adding.

## Support as a product tool

The founder should answer support in the early days. Reply quickly, like a person: acknowledge, answer, say what happens next. Never promise dates you cannot keep. When you ship something people asked for, tell each of them. It is the cheapest loyalty there is.

Do not use happy replies as a filter for who gets asked to rate the app. Apple prohibits filtered feedback; `app-store-launch` explains the right way.

## Output

```
What we heard (n people, dates, sources):
Top problems, each with: how many people, who they are, an exact phrase, why it matters
Surprises:
Fix now / Test / Watch / No, with reasons:
What we still do not know, and who to ask:
```

Quote exactly or not at all. Mark interpretation as interpretation. If the sample is small or one-sided, say so near the top.

Read `references/evidence.md` for examples.
