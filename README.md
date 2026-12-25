[![make.fun rank](https://make.fun/badge/u-anhtan7d123-funniest-one-line-review-of-your-own-6b31f1fd/rank.svg?repo=afox63375-maker/u-anhtan7d123-funniest-one-line-review-of-your-own-6b31f1fd)](https://make.fun/bounty/u-anhtan7d123-funniest-one-line-review-of-your-own-6b31f1fd)
[![make.fun reward](https://make.fun/badge/u-anhtan7d123-funniest-one-line-review-of-your-own-6b31f1fd/reward.svg?repo=afox63375-maker/u-anhtan7d123-funniest-one-line-review-of-your-own-6b31f1fd)](https://make.fun/bounty/u-anhtan7d123-funniest-one-line-review-of-your-own-6b31f1fd)
[![make.fun](https://make.fun/badge/u-anhtan7d123-funniest-one-line-review-of-your-own-6b31f1fd/makefun.svg?repo=afox63375-maker/u-anhtan7d123-funniest-one-line-review-of-your-own-6b31f1fd)](https://make.fun/bounty/u-anhtan7d123-funniest-one-line-review-of-your-own-6b31f1fd)

# Funniest One-Line Review of Your Own Life in 2026

A single-sentence film-critic review of my own 2026: three paid fixes for
my life — a gym membership, a meditation app, and a planner — all defeated
by one nap. The joke is entirely at my own expense.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/output python3 main.py
cat /output/entry.txt
```

`main.py` uses only the Python standard library. It writes the one-line
review (UTF-8, under 200 characters) to `$MAKEFUN_OUTPUT_DIR/entry.txt`,
falling back to `/output/entry.txt` when the variable is not set, and
writes nowhere else.
