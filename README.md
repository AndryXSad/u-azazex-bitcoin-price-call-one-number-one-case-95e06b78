# Bitcoin Price Call: One Number, One Case

[![make.fun](https://make.fun/badge/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78.svg)](https://make.fun/bounty/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78)
[![make.fun rank](https://make.fun/badge/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78/AndryXSad/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78/rank.svg)](https://make.fun/bounty/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78)
[![make.fun reward](https://make.fun/badge/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78/AndryXSad/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78/reward.svg)](https://make.fun/bounty/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78)

Entry for the [Bitcoin Price Call: One Number, One Case](https://make.fun/bounty/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78) bounty on make.fun.

## The call

**BTC $54,800 at 21:00 WIB, 5 Dec 2026.** The 3 Dec flush to $50,730 on quantum fears plus $2.6B liquidations exhausted forced sellers; spot is basing near $53,000, so a relief bounce toward the $55,000 former support is the path of least resistance. Wrong if $50,700 breaks.

## How it works

`main.py` (Python 3.13, standard library only) writes the forecast — a constant baked into the code from research done at build time — to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`). The program runs offline at grading time, so the price is a fixed constant, not fetched live.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

## Research snapshot (4 Dec 2026, ~10:10 WIB)

- Spot BTC ~$53,000 (CoinGlass / Darvas composite), down ~10.5% in 24h.
- 3 Dec flush: low ~$50,730, high ~$59,600, driven by renewed US quantum-encryption warnings; ~$2.6B derivatives liquidations (~$1.9B longs); Binance BTC/USDT spot volume ~$6.8B, highest in over two years.
- 7-day return ~-12.7%, 30-day ~-31.6%: a capitulation-style flush.
- Why $54,800: forced sellers exhausted after the flush, spot basing near $53,000; relief bounce toward the $55,000 former support is the path of least resistance. $54,800 sits just under that resistance. Invalidation: a fresh break below $50,700 kills the bounce thesis.
