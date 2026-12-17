#!/usr/bin/env python3
"""Check LinkedIn hooks against the format length rules before showing them.

Input: a text file (or stdin) with one hook per block. Each block starts with a
header line `## <format>` (dense, punchy, bomb, stacked, stacked-e), followed by
the hook exactly as it would appear on LinkedIn. Lines inside a hook are
separated by a blank line, the way LinkedIn renders a line break.

    ## punchy
    We made a client post look ugly on purpose.

    It got 3x the usual reach.

Usage: python3 check_hooks.py hooks.txt
Exit code 0 when every hook passes, 1 otherwise.
"""
import re
import sys

MAX_TOTAL = 210
MAX_LINE = 75
BANNED = [
    "game-changer", "game changer", "deep dive", "let that sink in", "read that again",
    "this changed everything", "they called me crazy", "here's the thing",
    "the truth is", "then it hit me", "i'm excited to share",
]
FILLER = ["actually", "basically", "very", "just", "really", "literally", "honestly"]
SETUP = [
    "i want to share", "here's what i learned", "let me tell you", "in this post",
    "i've been thinking about", "today i want to talk", "here's why",
]
EMOJI = re.compile("[\U0001F300-\U0001FAFF☀-➿]")

# format -> (number of lines allowed, per-line max, total min, total max)
RULES = {
    "dense": ((1, 1), None, 140, 160),
    "punchy": ((2, 2), 50, None, None),
    "bomb": ((1, 1), None, None, 50),
    "stacked": ((2, 3), 60, None, None),
    "stacked-e": ((3, 3), 50, None, None),
}


def parse(text):
    blocks, fmt, buf = [], None, []
    for raw in text.splitlines():
        m = re.match(r"^##\s*(\S+)", raw)
        if m:
            if fmt:
                blocks.append((fmt, buf))
            fmt, buf = m.group(1).lower(), []
        elif fmt is not None:
            buf.append(raw.rstrip())
    if fmt:
        blocks.append((fmt, buf))
    hooks = []
    for fmt, lines in blocks:
        lines = [l for l in lines if l.strip()]
        hooks.append((fmt, lines))
    return hooks


def check(fmt, lines):
    problems = []
    if fmt not in RULES:
        return [f"unknown format '{fmt}' (use: {', '.join(RULES)})"]
    (lo, hi), per_line, tmin, tmax = RULES[fmt]
    text = " ".join(lines)
    total = sum(len(l) for l in lines)
    if not lo <= len(lines) <= hi:
        problems.append(f"{len(lines)} line(s); {fmt} needs {lo}" + (f"-{hi}" if hi != lo else ""))
    if total > MAX_TOTAL:
        problems.append(f"{total} chars total; max {MAX_TOTAL}")
    if tmin and total < tmin:
        problems.append(f"{total} chars; {fmt} needs at least {tmin} (rewrite longer, don't relabel)")
    if tmax and total > tmax:
        problems.append(f"{total} chars; {fmt} allows at most {tmax}")
    for i, l in enumerate(lines, 1):
        cap = per_line or MAX_LINE
        if fmt == "dense":
            continue  # one paragraph that wraps on its own
        if len(l) > cap:
            problems.append(f"line {i} is {len(l)} chars; max {cap}")
    low = text.lower()
    if "—" in text or "–" in text:
        problems.append("contains an em/en dash")
    if EMOJI.search(text):
        problems.append("contains an emoji")
    if "?" in text and fmt != "stacked":
        problems.append("question mark (only the data-question stacked hook may ask)")
    problems += [f"banned phrase: '{b}'" for b in BANNED if b in low]
    problems += [f"setup opener: '{s}'" for s in SETUP if low.startswith(s)]
    problems += [f"filler word: '{f}'" for f in FILLER if re.search(rf"\b{f}\b", low)]
    if re.search(r"\b[A-Z]{3,}(\s+[A-Z]{3,}){2,}\b", text):
        problems.append("a whole run of ALL CAPS; cap one or two words at most")
    return problems, total


def main():
    text = open(sys.argv[1]).read() if len(sys.argv) > 1 else sys.stdin.read()
    hooks = parse(text)
    if not hooks:
        print("No hooks found. Start each hook with a '## <format>' line.")
        return 1
    failed = 0
    for n, (fmt, lines) in enumerate(hooks, 1):
        result = check(fmt, lines)
        problems, total = result if isinstance(result, tuple) else (result, 0)
        status = "ok" if not problems else "FAIL"
        print(f"{n}. [{fmt}] {total} chars | {status}")
        for p in problems:
            print(f"   - {p}")
        failed += bool(problems)
    print(f"\n{len(hooks) - failed}/{len(hooks)} hooks pass.")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
