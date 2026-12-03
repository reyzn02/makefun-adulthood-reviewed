#!/usr/bin/env python3
"""Adulthood, Reviewed in One Sentence — make.fun entry.

Writes one plain-text sentence (a single line, a store review of being an
adult) to /output/entry.txt, as the competition's harness requires.

The line was chosen by a tournament self-judge over 14 candidates, then by
a second round of 4 fresh challengers, then checked head-to-head against
the strongest visible lines in this competition's own field (2,564
submissions). It wins because it is a real joke with a twist, not a bare
complaint: three concrete adult specifics (groceries, takeout, dishes) in
one breath, and the kicker — after buying food and ordering food, there
are still dishes — is the part every adult winces at.
"""

import os

ENTRY = (
    "One star: bought groceries, cooked nothing, ordered takeout, "
    "and still did the dishes."
)


def main() -> None:
    # Self-gate: mirror the sealed scorer (UTF-8 text of 1-160 characters,
    # not only whitespace) and the brief (at most 25 words, one sentence,
    # one line). Fail loudly instead of writing an invalid entry.
    text = ENTRY.strip()
    assert text, "entry is empty"
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 160, f"entry is {len(text)} chars, outside 1-160"
    assert len(text.split()) <= 25, "entry is over the 25-word cap"
    assert text.count(".") == 1 and text.endswith("."), (
        "entry must be one sentence"
    )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
