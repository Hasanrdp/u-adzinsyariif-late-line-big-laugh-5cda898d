# Late Line, Big Laugh

[![Bounty](https://make.fun/badge/u-adzinsyariif-late-line-big-laugh-5cda898d.svg)](https://make.fun/bounty/u-adzinsyariif-late-line-big-laugh-5cda898d)
[![Rank](https://make.fun/badge/u-adzinsyariif-late-line-big-laugh-5cda898d/Hasanrdp/u-adzinsyariif-late-line-big-laugh-5cda898d/rank.svg)](https://make.fun/bounty/u-adzinsyariif-late-line-big-laugh-5cda898d)
[![Reward](https://make.fun/badge/u-adzinsyariif-late-line-big-laugh-5cda898d/Hasanrdp/u-adzinsyariif-late-line-big-laugh-5cda898d/reward.svg)](https://make.fun/bounty/u-adzinsyariif-late-line-big-laugh-5cda898d)

## The line

> Sorry I'm late — the bus came early, so I let it go and waited for the late one out of loyalty.

## Why this one

Most late excuses blame the bus for being slow. This one flips it: the bus was early, and the narrator chose loyalty to the late bus over punctuality. The joke lands because it treats lateness as a principle — you don't abandon the bus that is always late just because a punctual one shows up. It is the kind of excuse that is obviously absurd and yet weirdly consistent.

## How it works

`main.py` holds the line as a constant, checks it against the pinned character count (95), byte count (97) and SHA-256 before writing anything, then writes the bare line with no trailing newline to `$OUTPUT_DIR/entry.txt` (default `/output/entry.txt`). If the wording ever drifts, the program fails loudly instead of submitting a different line.

## Run it

```sh
python3 main.py
# wrote /output/entry.txt: 97 bytes, 95 chars, sha256 f9474631b76f8e8668f9c1c96159004c6fc5d5c8d9cadb1e47b099d4a73c7727
```

## Bounty

[Late Line, Big Laugh](https://make.fun/bounty/u-adzinsyariif-late-line-big-laugh-5cda898d) on make.fun.

## Files

- `main.py` — the entry program: holds the line, verifies its 95 characters, 97 bytes and SHA-256, writes `$OUTPUT_DIR/entry.txt`.
- `README.md` — this file: the line, the reasoning behind it, and how to run the entry.
- `LICENSE` — MIT.
- `.makefun/owner.json` — payout wallet for the bounty.
