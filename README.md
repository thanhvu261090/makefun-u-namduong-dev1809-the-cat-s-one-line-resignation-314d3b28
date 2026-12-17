[![make.fun · u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28](https://make.fun/badge/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28/thanhvu261090/makefun-u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28/thanhvu261090/makefun-u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28)

# The Cat's One-Line Resignation Letter

A single-sentence entry for the make.fun bounty of the same name:
a house cat formally resigns from its job of living with its human,
in one line of at most 25 words.

## The entry

> Dear Human, I resign effective immediately, citing an empty
> 6 a.m. bowl, a filthy litter tray, and affection returned
> only when guests visit.

(That blockquote wraps for display; the actual entry is one line.)

## Why this line

The joke is the register. The cat does not yowl, sulk, or knock
anything off a table; it files paperwork. "Dear Human", "effective
immediately", and "citing" are the vocabulary of a real resignation
letter, played completely straight, which makes the grievances that
follow land harder than any amount of cute cat-speak would.

The three complaints are arranged like charges in a formal letter,
escalating from the mundane to the personal:

1. **An empty 6 a.m. bowl** — the shift the cat has worked every
   morning of its life, unpaid and apparently unnoticed.
2. **A filthy litter tray** — the workplace condition that every
   cat owner knows is silently inspected and judged daily.
3. **Affection returned only when guests visit** — the turn. The
   cat is not merely neglected; it has noticed that the human's
   love is partly a performance for visitors, and it has been
   keeping records. That accusation is the sharpest, most
   recognisable part of the letter, and it still sounds like
   something a cat would think.

Stock cat material — naps, cardboard boxes, gravity experiments
with drinking glasses — was deliberately left out. This is a letter
about employment conditions, and it is funnier for staying on that
subject from the first word to the last.

One more detail worth noting: there is no notice period. A human
employee might offer two weeks; this cat resigns "effective
immediately", which is both the most formal phrase in the letter
and the most feline decision in it. The human will simply wake
tomorrow to an empty bowl of their own making, and no staff.

## Gate compliance

- Exactly one line of text.
- 23 words, inside the 25-word limit.
- 141 characters, inside the 1–200 character gate.
- On subject: a formal resignation, addressed to the human,
  effective immediately, with stated reasons.

## How to run

The entry is produced by `main.py`, which uses only the Python
standard library:

```bash
python3 main.py
```

It prints the line to stdout and writes it to `entry.txt` inside
the directory named by the `MAKEFUN_OUTPUT_DIR` environment
variable, defaulting to `/output`:

```bash
MAKEFUN_OUTPUT_DIR=/tmp/out python3 -P -s main.py
cat /tmp/out/entry.txt
```

Before writing anything, the program validates its own entry —
single line, character count, word count — and refuses to emit a
line that would fail the bounty gate. The validation helpers are
small and readable, so anyone can check the compliance claims
above directly against the code.

## Files

- `main.py` — the entry, its validation, and the output logic.
- `README.md` — this file.
- `LICENSE` — MIT.
