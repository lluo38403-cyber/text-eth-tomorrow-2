#!/usr/bin/env python3
"""Entry for the make.fun bounty: the sharpest ETH price call for tomorrow.

Writes the one-line price call to /output/entry.txt and prints it to stdout.
Python 3.13 standard library only; no third-party packages needed.
"""

from pathlib import Path

# The bounty entry text, exactly as submitted.
ENTRY_TEXT = (
    "ETH bounces to $1,480-$1,520 tomorrow: extreme fear (index 7) after a "
    "14% weekly slide usually marks a local bottom, and the $1,407 low held "
    "twice. A daily close below $1,407 invalidates the call."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY_TEXT + "\n", encoding="utf-8")
    print(ENTRY_TEXT)


if __name__ == "__main__":
    main()
