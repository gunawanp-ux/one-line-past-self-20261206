#!/usr/bin/env python3
"""One Line to Your Past Self Before That Trade.

make.fun one-line entry for @gunawan-pradasta.
Writes a single line (max 280 characters) — the warning you wish you
could send back to yourself right before that one trade — to
/output/entry.txt.

Usage:
    python3 main.py
    OUT_DIR=./output python3 main.py
"""

import os
import sys

ENTRY = (
    "That green candle isn't your genius, it's your exit liquidity "
    "— sell half now, and future you says thanks."
)

MAX_CHARS = 280


def main() -> int:
    line = ENTRY.strip()
    if not line:
        print("error: entry is empty", file=sys.stderr)
        return 1
    if len(line) > MAX_CHARS:
        print(f"error: entry is {len(line)} chars, over the {MAX_CHARS} limit",
              file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUT_DIR") or (
        "/output" if os.path.isdir("/output") else "output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)
    print(f"wrote {path} ({len(line)} chars)")
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
