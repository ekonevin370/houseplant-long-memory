#!/usr/bin/env python3
"""The Houseplant's Long Memory — make.fun entry.

Writes the note a neglected houseplant leaves for the person who forgot
to water it: one line, polite on the surface, cutting underneath.
"""

import os

ENTRY_TEXT = "Thank you for the lovely light — I've been enjoying it from my bone-dry soil for three weeks now."

MAX_CHARS = 200

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def entry_text():
    """Return the note, trimmed to the gate's 1-200 character limit."""
    text = ENTRY_TEXT.strip()
    if len(text) > MAX_CHARS:
        text = text[:MAX_CHARS].rstrip()
    return text


def main():
    text = entry_text()
    assert 1 <= len(text) <= MAX_CHARS, "entry must be 1-200 characters"
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
