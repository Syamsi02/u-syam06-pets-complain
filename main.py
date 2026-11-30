#!/usr/bin/env python3
"""Pets Complain: One Line, One Laugh — make.fun entry.

Writes one line, in a dog's voice, complaining about its human,
to /output/entry.txt. Pure standard library, deterministic.
"""

import os

LINE = (
    "You left for EIGHT HOURS and came back smelling like "
    "another dog. I have questions, and none of them are about dinner."
)

MAX_CHARS = 140


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    text = LINE.strip()
    assert 1 <= len(text) <= MAX_CHARS, "entry must be 1-140 characters"
    assert text.strip() == text and text, "entry must not be only whitespace"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
