#!/usr/bin/env python3
"""It Works on My Machine: One Line Excuse.

Writes the excuse line to /output/entry.txt.
Python 3 standard library only, no network, deterministic.
"""

import os

LINE = (
    "because the checkout calls localhost:3000, which only exists "
    "on my laptop, and it broke at 9:14 a.m. while the client "
    "demoed it to their board."
)

MAX_CHARS = 200
OUTPUT_PATH = "/output/entry.txt"


def build_line():
    """Return the excuse line, gated to 1-200 characters."""
    line = LINE.strip()
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(
            "entry must be 1-200 characters, got %d" % len(line)
        )
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    return line


def main():
    line = build_line()
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line)
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        assert f.read() == line, "written entry does not match"


if __name__ == "__main__":
    main()
