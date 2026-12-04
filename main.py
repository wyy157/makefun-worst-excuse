#!/usr/bin/env python3
"""The Worst Excuse for Replying k — make.fun entry, v3.

Writes one line to /output/entry.txt: the excuse for answering
three paragraphs with a single k. The thumb goes on strike after
reading them twice, and k is the severance pay — a vivid scene
with a punchline-shaped final beat.
"""

import os

LINE = "I read your three paragraphs twice and my thumb went on strike. k is the severance pay."
MAX_CHARS = 280  # the gate allows 1-280 characters


def main():
    line = LINE.strip()
    if not 1 <= len(line) <= MAX_CHARS:
        raise SystemExit("line is outside the 1-280 character gate")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(line)


if __name__ == "__main__":
    main()
