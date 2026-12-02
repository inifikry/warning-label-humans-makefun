#!/usr/bin/env python3
"""The Most Honest Warning Label for Humans.

Writes a single warning label line to /output/entry.txt.
Stdlib only, fully deterministic: the same bytes every run.
"""

import os

LABEL = "WARNING: Will agree to plans, cancel at the last minute, and feel guilty about it for a week."

OUTPUT_PATH = "/output/entry.txt"
MAX_WORDS = 25
MAX_CHARS = 180


def validate(text):
    """Gate check: 1-180 chars, one line, at most 25 words, not only whitespace."""
    assert text == text.strip(), "leading/trailing whitespace"
    assert "\n" not in text, "must be a single line"
    assert 1 <= len(text) <= MAX_CHARS, "character count out of range"
    assert text.strip(), "must not be only whitespace"
    assert len(text.split()) <= MAX_WORDS, "too many words"
    return text


def main():
    line = validate(LABEL)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # No trailing newline: the file is exactly one line, byte-identical to the label.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(line)


if __name__ == "__main__":
    main()
