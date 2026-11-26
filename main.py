#!/usr/bin/env python3
"""Funniest One-Line Out-of-Office Reply.

Writes a single one-line out-of-office auto-reply to /output/entry.txt.
The line must be 1-160 UTF-8 characters, one line, and read like a real
away message a person would actually switch on.
"""

import os

ENTRY = (
    "I'm out of the office \u2014 my inbox is in the care of my houseplant. "
    "It has no thumbs, no password, and somehow replies faster than I do."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Self-check gate: the file on disk must be byte-identical to ENTRY,
    # one line, 1-160 characters, and not only whitespace.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY, "entry.txt differs from ENTRY"
    assert "\n" not in written, "entry must be a single line"
    assert 1 <= len(written) <= 160, "entry must be 1-160 characters"
    assert written.strip(), "entry must not be only whitespace"


if __name__ == "__main__":
    main()
