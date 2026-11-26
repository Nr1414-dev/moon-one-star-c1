#!/usr/bin/env python3
"""The Moon Gets One Star — one-star review of the Moon (make.fun entry).

Writes the entry text to /output/entry.txt (exactly 86 characters, no
trailing newline).
"""

import os

ENTRY = "★☆☆☆☆ The Sea of Tranquility has no sea, no tranquility, just dust. False advertising."
OUT_PATH = "/output/entry.txt"


def main():
    with open(OUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(OUT_PATH, 0o644)


if __name__ == "__main__":
    main()
