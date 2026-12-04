#!/usr/bin/env python3
"""The Worst Excuse for Replying k — make.fun entry, v4.

Writes one line to /output/entry.txt: the excuse for answering
three paragraphs with a single k. The thumb goes on strike after
reading them twice, and k is all it will say — a vivid scene with
a punchline-shaped final beat.
"""

import os

TEXT = "I read your three paragraphs twice. My thumb went on strike — k is all it will say."
LIMIT = 280  # the gate allows 1-280 characters, no word limit


def entry_text():
    text = TEXT.strip()
    if not 1 <= len(text) <= LIMIT:
        raise SystemExit("line is outside the 1-280 character gate")
    return text


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(entry_text())


if __name__ == "__main__":
    main()
