---
name: linkedin-hook-writer
description: "Writes 8-10 LinkedIn hooks (the 1-3 lines shown before LinkedIn's '...more' cut) for a post draft or a topic, each in one of four formats with hard length rules, checked by a script before they are shown. Use when someone asks for LinkedIn hooks, a first line, a post opening, 'help me open this post', or pastes a LinkedIn draft and wants options; also when they ask about 'see more' clicks or truncation. Writes hooks only, not full posts or CTAs."
---

# LinkedIn Hook Writer

The hook is the text a reader sees before LinkedIn cuts the post with "...more". Its only job is to earn that click. It does not summarize the post or prove the author is smart; it opens a loop the reader wants closed.

This skill writes hooks only. No full posts, no CTAs.

## Hard limits (every format)

- A hook fits in the 3 visible lines before the cut.
- **A line break costs a whole visible line.** Treat every break as a decision.
- Whole hook: **210 characters max.** Any single line: **75 max** (longer lines wrap badly on mobile).
- On posts over 300 characters, end the hook on `.` `:` `…` or `...` so the cut looks deliberate.
- No em dashes, no emojis, no filler (actually, basically, very, just, really, literally, honestly).
- No stock phrases: game-changer, deep dive, let that sink in, read that again, this changed everything, they called me crazy, here's the thing, the truth is, then it hit me, I'm excited to share.
- No setup openers: "I want to share", "Here's what I learned", "Let me tell you", "In this post", "Here's why".
- No questions, except the data-question stacked hook when a chart is attached. A question lets the reader answer in their head and scroll on.
- Never invent a number. If the draft has no real figure, pick a different angle.

## The four formats

Each hook uses exactly one. The limits are fixed: if a hook breaks its format's limit, **rewrite it to fit; don't relabel it** as another format. After two failed rewrites, drop it and write a new angle.

| Format | Shape | Length |
|---|---|---|
| **Dense** | One paragraph, no breaks. Enough context to feel the stakes, not enough to resolve them. Best for stories and data that need a full sentence. | 140-160 chars total |
| **Punchy + context** | Short claim, line break, a second line that gives the reason to click. | 2 lines, each ≤ 50 |
| **Single-line bomb** | One charged, unfinished-feeling sentence. High risk: fails if it's predictable. | ≤ 50 chars |
| **Stacked** | 2-3 parallel lines that build a pattern the reader wants explained. | each line ≤ 60 (variant E: 3 lines ≤ 50) |

**Punchy + context variants** (rotate them; don't use the same one twice in a set):
- *Plain*: line 2 is a straight teaser.
- *Parenthetical*: line 2 in brackets, like an aside or an admission.
- *One capitalised word* in line 1 for weight. Never a whole line.
- *"After..." stack*: two "After [cost]..." lines, both setup. Works when media carries the payoff.

**Stacked variants** (pick one; stacked is never free-form):
- A. *Before/after*: `[year]: [state]. [metric]. [feeling].` twice. Show the gap, not how.
- B. *Parallel regret*: same sentence shape, each naming something avoided and why.
- C. *Data question*: a question pointing at an attached chart, then the buried insight. The only place a `?` is allowed.
- D. *Jargon cut-off*: three lines of the same structure in in-group terms; the third stops mid-sentence.
- E. *Problem, cost, twist*: three lines ≤ 50; the third is the reveal.

Examples of every format and variant: [references/sample-hooks.txt](references/sample-hooks.txt). They are invented to show the shape; match their structure, not their topics.

## What makes a hook work

1. **Mine the draft; don't start from the top.** The best hook is usually buried in the middle or end: the oddest result, the most specific number, the line the author nearly cut.
2. **Lead with the tension.** A specific number, a contrarian claim or a before/after goes first, not after setup.
3. **Reader first.** The reader should recognise their own problem before they realise it's a case study or a pitch. The brand name never comes first.
4. **Specific beats clever.** "Demo requests doubled in 6 weeks" beats "saw huge growth".
5. **Open a loop, don't close it.** The reader should feel a question forming, not an answer arriving.
6. **Short claim, then longer reframe.** A blunt first sentence earns the detail that follows.
7. **The full stop is load-bearing.** "Most dashboards get opened once. Ours gets opened daily." hits harder than a comma.
8. **Parentheticals do emotional work.** A bracketed admission ("(still)", "(it shouldn't)", "(I almost deleted it)") adds honesty and lowers the cost of clicking.
9. **Reframe an existing worry.** "Everyone's worried about X. Y is the bigger problem." borrows attention the reader already has.
10. **Admit the doubt.** Anti-hype, low-stakes or self-deprecating openers read as unguarded and get more trust than polished announcements.
11. **Name a belief that changed.** "I used to think X." The "but" is the whole curiosity gap; don't resolve it.
12. **Show proof before advice.** A real, checkable result earns the right to teach.
13. **Constrain your authority.** "I've tested 40 tools. If I could keep 3..." signals taste, not volume.
14. **Lead with failures.** "9 channels that didn't work, and 5 that did" is more credible than wins alone.
15. **Pick your audience out loud.** Saying who it's for (and who can scroll on) makes the right reader feel chosen.
16. **Warn gently.** On corrective posts, acknowledge why people do the thing before telling them to stop.
17. **Open a scene.** Two sentences: a situation the reader recognises, then the moment it turns.
18. **Pre-empt skepticism.** On sponsored or self-promotional posts, a bracketed disclaimer inside the hook keeps the reader long enough for the context.
19. **Use urgency only when it's real.** A countdown works for a live event and nothing else.

## Register

Match the author's voice. B2B and data posts use standard capitalisation and let numbers carry the weight. Casual personal-brand voices sometimes write all lowercase; use it only if the author already does. Lowercase in a B2B post reads as careless. If the user has stated a capitalisation preference, it wins.

## By post type

- **Data or framework post**: hook from the most surprising number or the counterintuitive claim. Never lead with the method.
- **Personal story**: hook from the contrast, the hidden cost, or the belief that changed. Never lead with credentials.
- **Announcement**: hook from the problem or the origin, or admit the low stakes. Never "excited to announce".
- **Opinion**: hook from the most arguable specific claim. "Hot take:" is fine if what follows is specific.
- **Sponsored**: pre-empt the skepticism inside the hook. Never open with the brand.

## With media

Media changes which format fits best, never the limits.
- Text only: the hook carries everything; lean Dense or Punchy + context.
- Strong image or video: leave more unresolved; lean Bomb or short Punchy + context.
- Chart or table: stacked variant C.

## Workflow

**Given a draft:**
1. Read the whole draft. List the hookable material: buried results, real numbers, contrarian claims, recognisable pain.
2. Identify the post type and the author's register.
3. Write 10-12 candidates across at least three formats.
4. Put them in a file in the checker's format (`## dense`, `## punchy`, `## bomb`, `## stacked`, `## stacked-e`, then the hook with blank lines between its lines) and run:
   `python3 scripts/check_hooks.py <file>`
5. Rewrite every FAIL to fit its format; drop what can't be saved. Re-run until everything passes. Keep the best 8-10.
6. Present them (format below), then the top 3 picks.
7. Ask whether the post will have an image, video or carousel; if so, offer to tune the top picks for it.

**Given only a topic:** don't write yet. Ask for the raw material first:
- What's the most surprising result or number, or the thing you almost left out?
- Is there a before/after, a belief that changed, or something that failed first?
- Who's it for: a B2B audience or a personal-brand audience?

Write once you have at least one real number, moment or claim, then follow steps 3-7.

## Output

```
1. <hook exactly as it would appear on LinkedIn>

Format: Dense | Punchy + context | Single-line bomb | Stacked
Characters: <count> | ok
Why: <one sentence on why this angle fits this post>
```

Only passing hooks are shown. No "over limit" notes, no "reclassified" labels.

Then, as plain text:

TOP 3 PICKS:
#X - <reason>
#X - <reason>
#X - <reason>
