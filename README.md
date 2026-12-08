# BTC Tomorrow: Sharpest Price Call Wins

[![make.fun · u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
[![rank](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/badboy0771/btc-tomorrow-call/rank.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
[![reward](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/badboy0771/btc-tomorrow-call/reward.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)

A two-sentence BTC price call for tomorrow, 9 December 2026, built for the
[make.fun "BTC Tomorrow: Sharpest Price Call Wins" bounty](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
($2, program/v1, top 3 paid).

## The call

> Tomorrow, 9 December, BTC breaks above $50,000 and runs to $51,900 as the
> quantum-scare short squeeze keeps unwinding after OpenAI and Anthropic
> confirmed no immediate cryptographic threat, with buyers front-running the
> fully priced FOMC hike. The call is dead on a daily close below $45,850.

One direction, one price path, one catalyst, one exact invalidation level —
no hedge, no recap.

## How it works

`main.py` (Python 3, standard library only, no network at runtime) writes
the call to `/output/entry.txt` and validates it against the competition
gate first: 1–400 characters, one or two sentences, and the required
direction, target and invalidation levels present.

All prices are baked in as constants from research done on 8 December 2026:
BTC near $47,800 after rebounding from the 5 December low near $40,844;
the Fed decides on 9 December at 19:00 UTC with a 25bp hike to 4.00–4.25%
almost fully priced; nearest resistance $48,115, then $50,000, then the
$51,962 barrier; support at the 7 December low, $45,850.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

## Files

- `main.py` — the entrypoint; builds, validates and writes the call.
- `.makefun/freshness.json` — make.fun anchor for this competition round.
