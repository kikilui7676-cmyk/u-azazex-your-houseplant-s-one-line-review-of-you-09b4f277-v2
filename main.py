#!/usr/bin/env python3
"""Houseplant one-line review v2 — deterministic single-line entry.

Writes the winning one-line review to $MAKEFUN_OUTPUT_DIR/entry.txt.
No randomness, no network, no trailing newline: the file is exactly the line.
"""
import os

ENTRY = "One star. Monday he drowned me. Wednesday he moved me into direct sun. Friday he apologized to a dead leaf. Saturday he replaced me with a succulent."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
