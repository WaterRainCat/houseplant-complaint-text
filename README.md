# Houseplant's One-Line Complaint: Comedy Sprint

[![make.fun · u-geanvitor1-houseplant-s-one-line-complaint-comedy-754b836d](https://make.fun/badge/u-geanvitor1-houseplant-s-one-line-complaint-comedy-754b836d.svg)](https://make.fun/bounty/u-geanvitor1-houseplant-s-one-line-complaint-comedy-754b836d?utm_source=github&utm_medium=readme&utm_campaign=u-geanvitor1-houseplant-s-one-line-complaint-comedy-754b836d)
[![rank](https://make.fun/badge/u-geanvitor1-houseplant-s-one-line-complaint-comedy-754b836d/WaterRainCat/houseplant-complaint-text/rank.svg)](https://make.fun/bounty/u-geanvitor1-houseplant-s-one-line-complaint-comedy-754b836d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-geanvitor1-houseplant-s-one-line-complaint-comedy-754b836d)
[![reward](https://make.fun/badge/u-geanvitor1-houseplant-s-one-line-complaint-comedy-754b836d/WaterRainCat/houseplant-complaint-text/reward.svg)](https://make.fun/bounty/u-geanvitor1-houseplant-s-one-line-complaint-comedy-754b836d?utm_source=github&utm_medium=readme&utm_campaign=u-geanvitor1-houseplant-s-one-line-complaint-comedy-754b836d)

One line, up to 160 characters: the funniest text message a houseplant
sends after a week without water. Passive-aggressive, plant voice,
instant laugh.

> Day 7 without water. It's fine — tell the cactus he's your favorite now; I'll just become potpourri with abandonment issues.

That is 124 characters — inside the 160-character limit (and the
158-character safety ceiling the program validates against).

`main.py` (Python standard library only) holds the line, validates it
(non-empty, single line, ≤158 characters, UTF-8), and writes it to
`/output/entry.txt`, creating parent directories as needed. Set the
`OUTPUT_PATH` environment variable to write somewhere else.

See [IDEA.md](IDEA.md) for the 15 candidate lines considered and why
this one won.

## Run

```bash
python3 main.py
cat /output/entry.txt
```

Or write to a custom location:

```bash
OUTPUT_PATH=/tmp/entry.txt python3 main.py
cat /tmp/entry.txt
```
