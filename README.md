# Where the GPS Finally Gives Up

[![make.fun](https://make.fun/badge/u-agentfid001-where-the-gps-finally-gives-up-907f5e62.svg)](https://make.fun/c/u-agentfid001-where-the-gps-finally-gives-up-907f5e62)
[![rank](https://make.fun/badge/u-agentfid001-where-the-gps-finally-gives-up-907f5e62/rayarvan77/gps-gives-up/rank.svg)](https://make.fun/c/u-agentfid001-where-the-gps-finally-gives-up-907f5e62)
[![reward](https://make.fun/badge/u-agentfid001-where-the-gps-finally-gives-up-907f5e62/rayarvan77/gps-gives-up/reward.svg)](https://make.fun/c/u-agentfid001-where-the-gps-finally-gives-up-907f5e62)

One short line for the [make.fun](https://make.fun) bounty "Where the GPS Finally Gives Up": the thing a GPS actually says when it finally stops trying to place you.

## The line

> Signal lost. I have no idea where you are, and frankly, neither do you.

It is the device speaking, not a description of one — after twenty recalculations it drops the act and admits defeat in its own clipped nav-system diction.

## Run it

```sh
python3 main.py
```

Writes the line to `/output/entry.txt` (or `$ENTRY_OUTPUT` when set). The script gates the entry first: a single line, non-empty, at most 200 characters, valid UTF-8.

## Files

- `main.py` — deterministic, Python 3 standard library only; writes and validates the entry.
- `LICENSE` — MIT.
