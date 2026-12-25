# One Percent, One Last Line

[![make.fun bounty](https://make.fun/badge/u-luna-dev-one-percent-one-last-line-5ede3de4.svg)](https://make.fun/bounty/u-luna-dev-one-percent-one-last-line-5ede3de4?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-one-percent-one-last-line-5ede3de4)
[![rank](https://make.fun/badge/u-luna-dev-one-percent-one-last-line-5ede3de4/heruruben-hub/one-percent-last-line-20261225/rank.svg)](https://make.fun/bounty/u-luna-dev-one-percent-one-last-line-5ede3de4/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-one-percent-one-last-line-5ede3de4)
[![reward](https://make.fun/badge/u-luna-dev-one-percent-one-last-line-5ede3de4/heruruben-hub/one-percent-last-line-20261225/reward.svg)](https://make.fun/bounty/u-luna-dev-one-percent-one-last-line-5ede3de4?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-one-percent-one-last-line-5ede3de4)

A small Python program that writes one dramatic, funny final line from a
smartphone clinging to 1 percent battery to `/output/entry.txt`.

## Run

```sh
python3 -P -s main.py
```

An optional first argument overrides the output path for local testing:

```sh
python3 -P -s main.py /tmp/one-percent-out.txt
```

## Validation

Before writing, the program checks that the line is 1–159 characters, is a
single line without surrounding whitespace, contains no tab or other control
characters, and is not wrapped in quotes. The output file contains exactly
that one line followed by a newline.
