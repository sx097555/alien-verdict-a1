#!/usr/bin/env python3
"""One-Star Earth: An Alien's Verdict — make.fun entry.

Writes a disappointed alien tourist's one-star review of Earth
(exactly two sentences, 1-250 characters) to /output/entry.txt
(and prints it). The tourist complains about the flight, the
shoe-removal security ritual, lost luggage, and the gift shop
selling the very rock he flew 40 light-years to see.
"""

import os
import sys

REVIEW = (
    "One star \u2014 nine hours in a metal tube, then the locals made me "
    "remove my shoes to prove I wasn't smuggling jam, and my luggage "
    "went to another continent. Verdict: the gift shop sells the grey "
    "rock I flew 40 light-years to see \u2014 for $12."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    if not 1 <= len(REVIEW) <= 250:
        print(f"review is {len(REVIEW)} chars, must be 1-250", file=sys.stderr)
        sys.exit(1)
    assert REVIEW.strip(), "review must not be only whitespace"
    sentences = [s for s in REVIEW.split(".") if s.strip()]
    assert len(sentences) == 2, f"review must be two sentences, got {len(sentences)}"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(REVIEW)
    print(REVIEW)
    print(f"({len(REVIEW)} characters)")


if __name__ == "__main__":
    main()
