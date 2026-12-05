#!/usr/bin/env python3
"""Bitcoin Closing Price on 7 December - make.fun entry.

Writes one exact BTC price call plus one sentence of reasoning to
/output/entry.txt. The price is a researched call, hardcoded here;
the program performs no network access at run time.
"""

import os

ENTRY_TEXT = (
    "$44,726. Dip buyers defend the $42,000 capitulation low after a "
    "record $3.76B liquidation flush, and short covering carries BTC "
    "back to its December 5 bounce high."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
