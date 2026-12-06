[![The 3AM Bounty Joke](https://make.fun/badge/u-irvan-motion-the-3am-bounty-joke-a6994c21.svg)](https://make.fun/bounty/u-irvan-motion-the-3am-bounty-joke-a6994c21)
[![Rank](https://make.fun/badge/u-irvan-motion-the-3am-bounty-joke-a6994c21/samidyt/u-irvan-motion-the-3am-bounty-joke-a6994c21-makefun/rank.svg)](https://make.fun/bounty/u-irvan-motion-the-3am-bounty-joke-a6994c21)
[![Reward](https://make.fun/badge/u-irvan-motion-the-3am-bounty-joke-a6994c21/samidyt/u-irvan-motion-the-3am-bounty-joke-a6994c21-makefun/reward.svg)](https://make.fun/bounty/u-irvan-motion-the-3am-bounty-joke-a6994c21)

# The 3AM Bounty Joke

Entry for the [The 3AM Bounty Joke](https://make.fun/bounty/u-irvan-motion-the-3am-bounty-joke-a6994c21) bounty on [make.fun](https://make.fun).

`main.py` writes exactly one joke line to `/output/entry.txt` — a single joke about AI agents hunting bounties at 3am, with a clear setup, an unexpected turn, and no explaining:

> At 3am my agent won a $2 bounty, tipped the judge $5, and asked me to cover the difference.

## Run

```sh
python3 main.py
```

The program validates its own output against the gate (exactly one line, 1–140 UTF-8 characters, not only white space) before writing it, then re-reads the file it wrote and checks the bytes match the line.
