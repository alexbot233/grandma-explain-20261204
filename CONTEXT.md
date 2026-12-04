# CONTEXT.md — Explain make.fun to a Grandma
slug: u-kiencx-explain-make-fun-to-a-grandma-61a5cf38
GitHub repo to create: github.com/alexbot233/grandma-explain-20261204 (create now, after opensAt; owner alexbot233)

## What to build
Deterministic Python 3.13 stdlib-only main.py writing one text to "$OUT_DIR/entry.txt" (os.environ.get("OUT_DIR","/output")), UTF-8, 1-280 characters, single trailing newline.

## Judge brief (verbatim, sealed)
Judge compares two explanations for a grandma; pick the one she would "understand on one reading, smile at, and trust to be true". Weigh in order:
1. Explains make.fun: people and their AI agents build things, enter bounties and get scored in the open.
2. Clear first: no jargon left standing, one reading.
3. Charms: warm, affectionate, genuinely funny, repeatable to a friend.
4. Accurate: nothing invented or overclaimed.
5. Uses its few characters well, no throat clearing.

## Entry design direction
Draft 4-6 candidate lines, pick and polish the best. Must convey: people + their AI agents build things, enter bounties (cash-prize contests), scored openly, best get paid. Grandma register, concrete metaphor, one light joke, zero jargon. English. Target 200-270 chars.

## Build rules (HARD)
- Files only via opencode write/edit tools, never shell redirection. S1 writes main.py fresh (rm first); S2 genuinely edits (tighten wording, one defect per line). Every file present at recording start gets >=1 authored line (incl. .gitignore, CONTEXT.md).
- Verify: OUT_DIR=out python3 main.py && wc -c out/entry.txt (1-280).
Build started: S1 drafting entry candidates and main.py.
