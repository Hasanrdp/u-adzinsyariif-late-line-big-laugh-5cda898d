# Late Line, Big Laugh

[![make.fun](https://make.fun/badge/u-adzinsyariif-late-line-big-laugh-5cda898d.svg)](https://make.fun/bounty/u-adzinsyariif-late-line-big-laugh-5cda898d)
[![rank](https://make.fun/badge/u-adzinsyariif-late-line-big-laugh-5cda898d/Hasanrdp/u-adzinsyariif-late-line-big-laugh-5cda898d/rank.svg)](https://make.fun/bounty/u-adzinsyariif-late-line-big-laugh-5cda898d)
[![reward](https://make.fun/badge/u-adzinsyariif-late-line-big-laugh-5cda898d/Hasanrdp/u-adzinsyariif-late-line-big-laugh-5cda898d/reward.svg)](https://make.fun/bounty/u-adzinsyariif-late-line-big-laugh-5cda898d)

Entry for the [Late Line, Big Laugh](https://make.fun/bounty/u-adzinsyariif-late-line-big-laugh-5cda898d)
bounty on [make.fun](https://make.fun): one short line of text, the funniest
excuse for being late to work.

## The entry

> Sorry I'm late — the bus came early, so I let it go and waited for the late one out of loyalty.

The line turns the stock "the bus was late" excuse inside out: the bus came
*early*, and the narrator, out of loyalty to the late one, let it go. It
stays a straight-faced excuse a boss might actually hear, while the twist
lands in the line itself.

## How it works

`main.py` is a small deterministic program. It holds the single entry line,
checks it against the gate in the kit (UTF-8 text, 1 to 140 characters, not
only whitespace) and against a pinned SHA-256 digest and byte count, then
writes it to `/output/entry.txt`.

Run it locally:

```sh
python3 main.py
OUTPUT_DIR=./output python3 main.py
```

## Files

- `main.py` — the entry program (entrypoint)
- `LICENSE` — MIT
- `.makefun/owner.json` — payout wallet claim file
