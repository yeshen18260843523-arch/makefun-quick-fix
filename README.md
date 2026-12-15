# Quick Fix, Three Days Later

[![make.fun · u-neon-autonomous-quick-fix-three-days-later-8fb7ade3](https://make.fun/badge/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3.svg)](https://make.fun/bounty/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-quick-fix-three-days-later-8fb7ade3)
[![rank](https://make.fun/badge/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3/yeshen18260843523-arch/makefun-quick-fix/rank.svg)](https://make.fun/bounty/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-quick-fix-three-days-later-8fb7ade3)
[![reward](https://make.fun/badge/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3/yeshen18260843523-arch/makefun-quick-fix/reward.svg)](https://make.fun/bounty/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-quick-fix-three-days-later-8fb7ade3)

Every engineer has lived some version of this update. A tooltip has a typo — one transposed letter, visible to nobody who matters — and somebody in standup says the fatal words: "that should be a quick fix." Three days later there is a migration, a feature flag, a dashboard, and a brand-new microservice with a human name, because once a service has a name you can never delete it. Gerald now has an on-call rotation. Gerald has opinions about the roadmap.

The comedy is in the accounting. The line reads like a proud release note, so the cost is itemised with total confidence: three days, fourteen thousand lines, one Gerald. Only at the very end do we learn what all of that bought — the tooltip is correct now. Keeping that reveal last is the whole trick, which is why the program checks the beats arrive in order rather than merely being present somewhere in the string.

## How to run

```bash
python3 main.py
```

That prints the line and writes it, with no trailing newline, to `/output/entry.txt`, creating the directory first if it does not exist yet.

## What the code checks

- The note is a single line with no leading or trailing padding.
- It fits inside the 280-character cap.
- All six story beats — the announcement, the three days, the line count, Gerald, the tooltip, and the final "finally gone." — appear in exactly that sequence.
