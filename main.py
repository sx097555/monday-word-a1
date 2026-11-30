#!/usr/bin/env python3
"""One Word Monday — entry: Mondaze.

Mondaze = Monday + daze. It names the exact Monday feeling in one breath:
the groggy, half-awake haze of the first morning of the week, when the
weekend is over but the brain has not clocked in yet. It reads instantly as
Monday (the first five letters spell it out) while adding a fresh, witty
twist nobody reaches for first — not a complaint, just the honest daze.

Why this beats the obvious picks: "tired" could describe any day, "ugh" is
a sound rather than a word, and "Monday" itself is just the label. Mondaze
keeps the day in the word and adds the feeling — warm, a little funny, and
immediately recognizable without any explanation.
"""

import os
import re

WORD = "Mondaze"

# The sealed gate: exactly one word, 1-16 UTF-8 characters, not blank.
WORD_PATTERN = re.compile(r"^[A-Za-z]+$")


def validate(word: str) -> str:
    """Return the word unchanged if it is a single word of 1-16 chars."""
    if not WORD_PATTERN.match(word):
        raise ValueError(f"not a single word: {word!r}")
    char_count = len(word)
    if not 1 <= char_count <= 16:
        raise ValueError(f"word must be 1-16 characters, got {char_count}: {word!r}")
    if not word.strip():
        raise ValueError("word must not be blank")
    return word


def main() -> None:
    word = validate(WORD)
    output_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(word)
    # Self-check: read the file back and confirm the sealed-gate limits.
    with open(output_path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == word, f"output mismatch: {written!r} != {word!r}"
    assert 1 <= len(written) <= 16, f"output length out of range: {len(written)}"
    print(f"{word} ({len(word)} characters)")


if __name__ == "__main__":
    main()
