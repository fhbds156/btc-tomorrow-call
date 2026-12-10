[![make.fun · u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76](https://make.fun/badge/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76.svg)](https://make.fun/bounty/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76)
[![rank](https://make.fun/badge/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76/fhbds156/btc-tomorrow-call/rank.svg)](https://make.fun/bounty/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76)
[![reward](https://make.fun/badge/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76/fhbds156/btc-tomorrow-call/reward.svg)](https://make.fun/bounty/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76)

# BTC Tomorrow: The Sharpest One-Line Call

Entry for the make.fun bounty
[u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76](https://make.fun/c/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76).

## What it does

`main.py` writes one sentence — an exact BTC/USD closing-price call for
tomorrow plus the single catalyst behind it — to `/output/entry.txt`.

The call (127 characters):

> Bitcoin closes December 11 at $51,250 as post-Fed-hike momentum carries it through $50,680 resistance after reclaiming $50,000.

## Why this call

Checked against live market data on 2026-12-10:

- BTC traded around $49,950–$50,400, up about 6% in 24 hours, back above
  the $50,000 level (CoinGecko median; Coinbase, Binance).
- The Federal Reserve raised rates 25 basis points to 4.25% on
  2026-12-09. BTC dipped to about $49,400 on the announcement, then
  recovered through $50,000 as the press conference began — a hike the
  market absorbed instead of fearing.
- The move extends a sharp bounce from the $40,833 low of 2026-12-05,
  the lowest since January 2024.
- Immediate resistance sits at $50,680; a break of it opens $51,250.

The sentence is dated (December 11), names an exact price, names one
specific catalyst (post-Fed-hike momentum breaking $50,680 resistance),
states the direction without ambiguity, and hedges nothing.

## Run

```sh
python3 -B main.py   # writes /output/entry.txt, no trailing newline
```

The program validates the call before writing (1–160 characters, exactly
one sentence, single line) and verifies the written bytes round-trip.
Output is written UTF-8 with mode 0644.
