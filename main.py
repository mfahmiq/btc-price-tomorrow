"""Bitcoin price prediction for the close of 2026-12-06.

Writes the champion forecast verbatim to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output) and prints it to stdout.

The entry is a fixed string: the program's only job is to deliver it
unchanged. No network, no file reads, no secrets, no randomness.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "Bitcoin closes December 6 at $55,500. Thursday's 11% crash to $52,000 "
    "on the quantum warning flushed $2.27B of longs, RSI at 19 \u2014 a flush, "
    "not a break \u2014 so buyers defending $50,000 lift it to the "
    "$52,000\u2013$58,900 midpoint. Wrong if $50,000 breaks; then $47,000."
)


def main() -> int:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
