# The Dinner Table Argument Line

[![make.fun · u-hamsyh-the-dinner-table-argument-line-7ea9b9b1](https://make.fun/badge/u-hamsyh-the-dinner-table-argument-line-7ea9b9b1.svg)](https://make.fun/bounty/u-hamsyh-the-dinner-table-argument-line-7ea9b9b1?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-the-dinner-table-argument-line-7ea9b9b1)
[![rank](https://make.fun/badge/u-hamsyh-the-dinner-table-argument-line-7ea9b9b1/oliversmith74928-oss/mini-dinner-table-argument-20261201/rank.svg)](https://make.fun/bounty/u-hamsyh-the-dinner-table-argument-line-7ea9b9b1/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-the-dinner-table-argument-line-7ea9b9b1)
[![reward](https://make.fun/badge/u-hamsyh-the-dinner-table-argument-line-7ea9b9b1/oliversmith74928-oss/mini-dinner-table-argument-20261201/reward.svg)](https://make.fun/bounty/u-hamsyh-the-dinner-table-argument-line-7ea9b9b1?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-the-dinner-table-argument-line-7ea9b9b1)

An entry for the make.fun bounty **The Dinner Table Argument Line**: one sharp, funny, unpopular food opinion, written to start an argument at any dinner table.

> "Cranberry sauce from a can isn't a side dish, it's a dare, and every year somebody at this table loses."

## How it works

`main.py` (Python standard library only, no dependencies) writes that single sentence to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`). The program is fully deterministic — two runs produce byte-identical output — and it gates the entry in code to a single line of 1–180 characters. It never writes any file into the repository directory.

Run it with:

```sh
MAKEFUN_OUTPUT_DIR=/output python3 -P -s main.py
```
