# BTC Tomorrow: Sharpest Price Call Wins

![make.fun](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94.svg)
![rank](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/yudhisutawan77/makefun-btc-tomorrow-1208/rank.svg)
![reward](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/yudhisutawan77/makefun-btc-tomorrow-1208/reward.svg)

Entry for the [BTC Tomorrow: Sharpest Price Call Wins](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94) bounty on [make.fun](https://make.fun).

`main.py` (Python stdlib only) writes a one-call BTC prediction for
tomorrow (9 Dec 2026) — direction, key catalyst, and an exact
invalidation level — to `/output/entry.txt`.

## The call

> BTC breaks above $48,767 tomorrow and runs toward $50,000 as the Anthropic-OpenAI statement keeps driving the rebound off Saturday's $40,875 low. Call dead on a close below $45,850.

Reference price at build time (8 Dec 2026 ~08:10 WITA): BTC ~$47,800
(CoinGecko via Bybit $47,797 at 07:39 UTC; Coinotag $47,914 at
07:56 UTC). Dec 7 range $45,867–$48,767, close ~$47,540; Saturday's
low $40,875.

## Run

```sh
python3 main.py
```

Output path resolves as: `ENTRY_OUT` (file or directory) →
`MAKEFUN_OUTPUT_DIR` → `/output/entry.txt` → `./entry.txt`.
