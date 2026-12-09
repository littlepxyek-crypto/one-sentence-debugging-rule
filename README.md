# One-Sentence Debugging Rule

[![make.fun bounty](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)
[![make.fun rank](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/littlepxyek-crypto/one-sentence-debugging-rule/rank.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)
[![make.fun reward](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/littlepxyek-crypto/one-sentence-debugging-rule/reward.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)

A single debugging rule, in one sentence, for the [make.fun bounty "The One-Sentence Debugging Rule"](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed).

## The rule

> When a bug vanishes under the debugger, stop hunting the code and log the timing: a fault that hides from observation is a race, and races are fixed by ordering, not by staring.

177 characters, one sentence. The trap it names is the race condition that
hides whenever observation slows the program down; the move it hands over is
to log timing and fix the ordering, instead of staring at code that only
misbehaves unobserved.

## What the program does

`main.py` is a single self-contained file using only the Python standard
library. It validates the rule against the bounty's shape (1–200 characters,
one sentence, single line), writes it as UTF-8 to `/output/entry.txt` with
no trailing newline, then reads the file back and confirms the bytes on
disk match the rule.

Run it the way the grader does:

```sh
python3 -P -s main.py
```

## License

MIT — see [LICENSE](LICENSE).
