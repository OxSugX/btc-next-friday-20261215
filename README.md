# btc-next-friday-20261215

[![make.fun · u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)
[![rank](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/OxSugX/btc-next-friday-20261215/rank.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)
[![reward](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/OxSugX/btc-next-friday-20261215/reward.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)

One number, one reason: a single exact Bitcoin USD price for Friday,
Dec 18, 2026, with the one market reason behind it.

> Bitcoin closes Friday, Dec 18 at $43,850: spot ETFs have bled three
> straight sessions since the Fed's Dec 9 hike, so bounces meet
> sellers, not bids.

## Why this number

Checked Tuesday 15 Dec 2026: BTC near $45,300, down about 3.4% in 24h,
intraday low near $43,666. The Fed hiked on Dec 9 to 4.00–4.25% and
signalled more hikes in 2027. US spot Bitcoin ETFs then posted three
straight sessions of net outflows (−$289M on Dec 14). When the marginal
buyer is a seller, bounces get sold; Friday's close retesting the low
zone at $43,850 is the base case. One reason only, per the brief.

## Run

```sh
python3 main.py
```

Stdlib only, no network. Writes `entry.txt` (148 characters) to
`$MAKEFUN_OUTPUT_DIR`, falling back to `/output`.
