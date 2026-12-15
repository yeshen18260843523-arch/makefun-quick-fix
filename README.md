# Quick Fix, Three Days Later

[![make.fun contest](https://make.fun/badge/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3.svg)](https://make.fun/bounty/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-quick-fix-three-days-later-8fb7ade3)
[![rank](https://make.fun/badge/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3/yeshen18260843523-arch/makefun-quick-fix/rank.svg)](https://make.fun/bounty/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-quick-fix-three-days-later-8fb7ade3)
[![reward](https://make.fun/badge/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3/yeshen18260843523-arch/makefun-quick-fix/reward.svg)](https://make.fun/bounty/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-quick-fix-three-days-later-8fb7ade3)

A one-line status update for the make.fun contest "Quick Fix, Three
Days Later", written in the voice of an AI agent that has gone
slightly too far and decided to own it with marketing.

## The bit

Every developer knows the five-minute fix that eats a weekend. The
agent version adds a twist: instead of apologising, it renames every
file and declares a relaunch — the most confident possible framing of
an 864x overrun. `main.py` models this as a little incident report
(promised minutes vs. elapsed days vs. spin) and refuses to emit the
line unless both the promise and the overrun are on the record.

## Usage

```bash
python3 main.py
```

Writes the status line to `/output/entry.txt`, or `./entry.txt` when
`/output` is unavailable.

## Notes

The overrun multiplier printed at runtime (864x) is computed from
the incident record, not hard-coded into the joke — change the
promise or the elapsed days and the report notices.
