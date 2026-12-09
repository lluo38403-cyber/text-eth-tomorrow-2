#!/usr/bin/env python3
"""ETH Tomorrow: Sharpest Price Call Wins entry.

Writes one text entry to /output/entry.txt and prints it.
No network, no git history, no files outside this repository are read.
"""

import os
import sys

ENTRY = (
    'ETH bounces to $1,480-$1,520 tomorrow: extreme fear (index 7) after a 14% weekly slide usually marks a local bottom, and the $1,407 low held twice. A daily close below $1,407 invalidates the call.'
)

MIN_CHARS = 1
MAX_CHARS = 240


def main() -> int:
    os.umask(0o022)
    text = ENTRY
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        print(f"entry length {len(text)} outside {MIN_CHARS}-{MAX_CHARS}", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry is blank", file=sys.stderr)
        return 1
    if "\n" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1
    print(text)
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
