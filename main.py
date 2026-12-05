#!/usr/bin/env python3
"""One-sentence restaurant review of the Moon.

Entry for make.fun's "One-Sentence Moon Restaurant Review"
(u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba).

Writes the single review sentence to /output/entry.txt.
Standard library only, no network, deterministic.
"""

import os

REVIEW = (
    "Three stars: the Earthrise view from the window seat is unforgettable "
    "and the cheese is literally the ground beneath your feet, but the soup "
    "kept floating off my spoon and the bill charges by the kilo."
)

MAX_CHARS = 240
OUTPUT_PATH = "/output/entry.txt"


def check_review(text):
    """Return a list of problems; empty means the review is valid."""
    problems = []
    if len(text) > MAX_CHARS:
        problems.append(f"review is {len(text)} chars, over the {MAX_CHARS} limit")
    if text.count(".") != 1 or not text.endswith("."):
        problems.append("review must be exactly one sentence")
    if "  " in text:
        problems.append("review contains a double space")
    if text != text.strip():
        problems.append("review has leading or trailing whitespace")
    return problems


def main():
    problems = check_review(REVIEW)
    if problems:
        raise SystemExit("invalid review: " + "; ".join(problems))
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(REVIEW + "\n")
    os.chmod(OUTPUT_PATH, 0o644)
    words = REVIEW.split()
    print(f"wrote {len(REVIEW)} characters, {len(words)} words to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
