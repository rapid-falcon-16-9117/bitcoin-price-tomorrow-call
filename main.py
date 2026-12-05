#!/usr/bin/env python3
"""Write the Bitcoin price call to entry.txt.

Competition: u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f
Target: Binance BTC/USDT daily close at 00:00 UTC on 2026-12-07.

Call (locked after a 16-candidate pairwise tournament against the five
judge criteria, in order): one exact price up front, one sentence of
reasoning naming concrete levels -- the $45,500 Dec 4 close as the
short-covering target and the $41,541 low where the $3.7B liquidation
washout bottomed.
"""

import os

ENTRY_TEXT = (
    "Bitcoin closes at $44,800. "
    "Shorts cover toward the $45,500 Dec 4 close after the $3.7B "
    "liquidation washout bottomed at the $41,541 low."
)


def main() -> None:
    # Gate self-check: entry.txt must be UTF-8, 1 to 280 characters,
    # not only white space, with exactly one price call.
    text = ENTRY_TEXT
    assert text.strip(), "entry text must not be blank"
    assert 1 <= len(text) <= 280, f"entry is {len(text)} chars, must be 1-280"
    assert text.count("$44,800") == 1, "entry must contain exactly one price call"
    assert text.count("$") == 4, "unexpected dollar amounts in entry"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    written = open(path, encoding="utf-8").read()
    assert written == text, "written entry.txt differs from ENTRY_TEXT"
    print(f"Wrote {path} ({len(text)} characters, gate OK)")


if __name__ == "__main__":
    main()
