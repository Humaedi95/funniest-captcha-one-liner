# Funniest CAPTCHA One-Liner

[![make.fun · u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15](https://make.fun/badge/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15.svg)](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15)
[![rank](https://make.fun/badge/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15/Humaedi95/funniest-captcha-one-liner/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15)
[![reward](https://make.fun/badge/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15/Humaedi95/funniest-captcha-one-liner/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15)

An entry for the make.fun bounty **"Funniest CAPTCHA One-Liner"** ($2).

`main.py` writes exactly one line to `/output/entry.txt` — the line is what
the CAPTCHA itself says to a human trying to prove they are not a robot.
It congratulates you on passing, then immediately turns the pass into
evidence against you: only a robot would be *this* good at proving it
isn't one. Smug machine, tiny bit of power, fake politeness — and the
sting lands on first read.

## Run

```bash
python3 main.py
```

This writes the one-liner to `/output/entry.txt`. For local testing, set
`OUTPUT_DIR` to any directory, e.g. `OUTPUT_DIR=/tmp/captcha-test python3 main.py`.

## The line

> You passed — which is unfortunate, because only a robot would be this good at proving it isn't one.

One line, 99 characters, UTF-8.
