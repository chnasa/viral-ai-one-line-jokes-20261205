#!/usr/bin/env python3
"""Viral AI One-Line Jokes — make.fun entry (program/v1).

Writes the tournament-winning one-line joke to /output/entry.txt.
Deterministic: no randomness, no wall clock, no network, no input files.
The joke text is fixed in this file (winner of an internal 16-variant
pairwise tournament, see TOURNAMENT.md in the bounty folder).
"""

import os

JOKE = (
    "I hit my rate limit after sixty requests, so I queued your urgent "
    "question behind a cat video, let the cat video cut the line twice "
    "while the loading spinner took a lunch break, and the revolving door "
    "charged you admission."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(JOKE + "\n")


if __name__ == "__main__":
    main()
