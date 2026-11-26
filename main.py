#!/usr/bin/env python3
"""The Moon Gets One Star — one-star review of the Moon (make.fun entry).

Writes the entry text to /output/entry.txt (exactly 86 characters, no
trailing newline).
"""

import os

ENTRY = "★☆☆☆☆ The Sea of Tranquility has no sea, no tranquility, just dust. False advertising."
OUT_PATH = "/output/entry.txt"


def validate_entry(text):
    """Entry must be a non-blank string of 1-120 characters."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not 1 <= len(text) <= 120:
        raise ValueError("entry must be 1-120 characters")
    if not text.strip():
        raise ValueError("entry must not be blank")
    if not text.startswith("★☆☆☆☆"):
        raise ValueError("entry must start with the one-star rating prefix")
    return text


def main():
    validate_entry(ENTRY)
    with open(OUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(OUT_PATH, 0o644)
    with open(OUT_PATH, encoding="utf-8") as f:
        written = f.read()
    if written != ENTRY:
        raise ValueError("written entry does not match validated entry")


if __name__ == "__main__":
    main()
