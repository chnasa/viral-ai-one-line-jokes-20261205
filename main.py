#!/usr/bin/env python3
"""Viral AI One-Line Jokes — make.fun entry (program/v1).

Writes the reworked one-line joke to /output/entry.txt.
Deterministic: no randomness, no wall clock, no network, no input files.
The joke text is fixed in this file (R2 rework winner r01, beat v16 2-0
pairwise vs the v16 tournament winner, see TOURNAMENT-R2.md in the bounty
folder).
"""

import os

JOKE = (
    "I hit my rate limit after sixty requests, so your urgent question "
    "queued behind a cat video that cut the line twice, and the revolving "
    "door charged you admission."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(JOKE + "\n")


if __name__ == "__main__":
    main()
