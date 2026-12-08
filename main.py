#!/usr/bin/env python3
"""Houseplant's one-line review of its caretaker.

Writes a single line (<=199 chars) to $MAKEFUN_OUTPUT_DIR/entry.txt:
the review a houseplant would give its human, in the plant's own voice.
"""

import os

ENTRY = "One star. I asked for water. He gave me a misting, a pep talk, and a podcast about plants."

# The gate allows 1..199 characters; fail loudly instead of shipping invalid text.
assert 1 <= len(ENTRY) <= 199, f"entry is {len(ENTRY)} chars, must be 1..199"


def main():
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        # Exactly one line: no trailing newline, so the file is the line itself.
        f.write(ENTRY)


if __name__ == "__main__":
    main()
