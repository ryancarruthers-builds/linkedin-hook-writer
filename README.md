# LinkedIn Hook Writer

A Claude skill that writes the first lines of a LinkedIn post: the 1-3 lines a reader sees before LinkedIn cuts the post with "...more". Give it a draft or a topic and it returns 8-10 hook options and its top 3 picks.

Most hook advice is a list of templates. This skill treats the hook as a length problem first: four formats, each with hard character limits, and a script that checks every hook before you see it. A hook that breaks its format gets rewritten, not quietly relabelled.

## What it does

- **Mines the draft for the hook.** The strongest opener is rarely the first paragraph. The skill looks for the buried result, the specific number and the line the author nearly cut.
- **Writes in four formats.** Dense (140-160 characters, one paragraph), punchy + context (two lines of 50 or fewer), single-line bomb (50 or fewer), and stacked (2-3 parallel lines, five variants).
- **Checks before it shows.** [`scripts/check_hooks.py`](skills/linkedin-hook-writer/scripts/check_hooks.py) tests each hook against its format's limits. It also flags em dashes, emojis, filler words, stock LinkedIn phrases, setup openers and stray questions.
- **Asks when there's nothing to work with.** Given only a topic, it asks for a real number, a changed belief or a failure before writing, and it never invents figures.

## Example

```
1. We cut our blog from 300 posts to 90 last spring, expecting traffic to drop for months. Signups from search went up within six weeks, for a dull reason.

Format: Dense
Characters: 152 | ok
Why: Leads with the counterintuitive result and holds back the reason.
```

More samples, one for every format and variant: [`references/sample-hooks.txt`](skills/linkedin-hook-writer/references/sample-hooks.txt).

## Try it

As a Claude Code plugin:

```
/plugin marketplace add ryancarruthers-builds/linkedin-hook-writer
/plugin install linkedin-hook-writer@linkedin-hook-writer
```

Or copy `skills/linkedin-hook-writer/` into `~/.claude/skills/`. In Claude.ai, upload the folder as a skill.

The checker runs by itself too (Python 3, no dependencies):

```
python3 skills/linkedin-hook-writer/scripts/check_hooks.py skills/linkedin-hook-writer/references/sample-hooks.txt
```

## Credit

I built this from what I learned watching [Diandra Escobar](https://www.youtube.com/@diandraescobarr)'s videos on LinkedIn content, especially her breakdown of [131 viral LinkedIn hooks](https://www.youtube.com/watch?v=Zc4E_K48v48). The format types and the "line breaks cost a whole line" idea come from her work. She also offers her own free hook-writing skill, linked from that video. The rules wording, the length checker and the sample hooks in this repo are mine.

## License

MIT
