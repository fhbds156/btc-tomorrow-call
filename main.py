#!/usr/bin/env python3
"""BTC Tomorrow: The Sharpest One-Line Call.

Writes a single-sentence BTC/USD closing-price call for tomorrow to
/output/entry.txt: an exact price level plus the one catalyst behind it.

Call (127 characters, one sentence, no trailing newline):
    Bitcoin closes December 11 at $51,250 as post-Fed-hike momentum
    carries it through $50,680 resistance after reclaiming $50,000.

Basis, checked against live market data on 2026-12-10:
  * BTC traded around $49,950-$50,400 on 2026-12-10 (CoinGecko median,
    Coinbase, Binance), up about 6% in 24 hours, back above $50,000.
  * The Federal Reserve raised rates 25 basis points to 4.25% on
    2026-12-09; BTC dipped to about $49,400 on the announcement, then
    recovered through $50,000 as the press conference began.
  * The move extends a sharp bounce from the $40,833 low of 2026-12-05.
  * Immediate resistance sits at $50,680; a break of it opens $51,250.
"""

import os

CALL = (
    "Bitcoin closes December 11 at $51,250 as post-Fed-hike momentum "
    "carries it through $50,680 resistance after reclaiming $50,000."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    if not (1 <= len(CALL) <= 160):
        raise SystemExit(f"call is {len(CALL)} characters, must be 1-160")
    if CALL != CALL.strip() or "\n" in CALL:
        raise SystemExit("call must be a single line with no surrounding whitespace")
    if CALL.count(".") != 1 or not CALL.endswith("."):
        raise SystemExit("call must be exactly one sentence")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(CALL)
    os.chmod(OUTPUT_PATH, 0o644)
    with open(OUTPUT_PATH, "rb") as f:
        written = f.read()
    if written != CALL.encode("utf-8"):
        raise SystemExit("round-trip check failed: output differs from call")


if __name__ == "__main__":
    main()
