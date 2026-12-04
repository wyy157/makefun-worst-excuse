#!/usr/bin/env python3
"""The Worst Excuse for Replying k to a Three-Paragraph Message — make.fun entry.

Writes a single line to /output/entry.txt: the excuse for replying
k to a three-paragraph message. Specific and vivid — three paragraphs
read twice, every word felt — and it lands like a punchline in the
last few words.
"""


def excuse():
    return (
        "I read your three paragraphs twice, felt every word, and "
        "then my thumb filed for emotional bankruptcy - k was the "
        "settlement."
    )


MAX_CHARS = 280


def main():
    line = excuse()
    if not line or not line.strip():
        raise SystemExit("entry must not be empty")
    if len(line) > MAX_CHARS:
        raise SystemExit(f"entry is {len(line)} characters, over the {MAX_CHARS} limit")
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
