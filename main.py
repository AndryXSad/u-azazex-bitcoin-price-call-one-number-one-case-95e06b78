"""Bitcoin Price Call: One Number, One Case.

Writes one 280-character forecast to /output/entry.txt: a specific
BTC/USD price for 21:00 WIB (14:00 UTC) on 5 December 2026 plus the
reasoning behind it. The program runs offline at grading time, so the
forecast is a constant baked into the code from research done at build
time (4 December 2026, ~10:10 WIB).

Research snapshot (4 Dec 2026, ~10:10 WIB):
- Spot BTC ~$53,000 (CoinGlass / Darvas composite across Binance,
  Coinbase, OKX, Bybit, Kraken), down ~10.5% in 24h.
- 3 Dec flush: intraday low ~$50,730, high ~$59,600; the sell-off was
  driven by renewed US quantum-encryption warnings, with ~$2.6B of
  derivatives liquidations (~$1.9B longs) and Binance BTC/USDT spot
  volume of ~$6.8B, its highest in over two years.
- 7-day return ~-12.7%, 30-day ~-31.6%: a capitulation-style flush,
  not a slow bleed.

Why $54,800: after a flush that low, forced sellers are exhausted and
spot is basing near $53,000. The path of least resistance over the
next ~35 hours is a relief bounce toward the $55,000 former support
(now resistance). $54,800 sits just under that level: high enough to
be a real bounce call, low enough to be reachable without breaking
resistance. Invalidation is explicit: a fresh break below $50,700
(the flush low) kills the bounce thesis.
"""

import os

ENTRY = (
    "BTC $54,800 at 21:00 WIB, 5 Dec 2026. The 3 Dec flush to $50,730 "
    "on quantum fears plus $2.6B liquidations exhausted forced sellers; "
    "spot is basing near $53,000, so a relief bounce toward the $55,000 "
    "former support is the path of least resistance. Wrong if $50,700 "
    "breaks."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    text = ENTRY
    assert 1 <= len(text) <= 280, f"entry is {len(text)} chars, must be 1-280"
    assert text.strip(), "entry must not be whitespace only"
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
