#!/usr/bin/env python3
"""One-line Yelp review by a game character rating the player.

Stdlib only. Writes the entry line to entry.txt inside the output
directory the grader provides (MAKEFUN_OUTPUT_DIR, else OUT_DIR).
"""

import os
import sys

ENTRY = (
    "4 stars: she loots every house, apologizes to every chair she "
    "bumps, and still hasn't told the village elder his son is fine "
    "\u2014 I carry the letter. It's been 6 years."
)

MAX_CHARS = 199


def validate(text):
    """Gate mirror: UTF-8 text, 1..199 characters, not only whitespace."""
    if not text.strip():
        raise ValueError("entry is empty")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, cap is {MAX_CHARS}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be one line")
    text.encode("utf-8")  # raises if not encodable
    return text


def render(text):
    """Exact bytes written to entry.txt: the line, no trailing newline."""
    return validate(text).encode("utf-8")


def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUT_DIR") or "/output"


def main():
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "wb") as fh:
        fh.write(render(ENTRY))
    return 0


if __name__ == "__main__":
    sys.exit(main())
