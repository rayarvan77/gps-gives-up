#!/usr/bin/env python3
"""Where the GPS Finally Gives Up.

Writes the single line a navigation device says when it stops
trying to place you, to the entry output file.

Usage:
    python3 main.py
    ENTRY_OUTPUT=/some/path/entry.txt python3 main.py

The entry is one line, plain UTF-8 text. The script refuses to
write anything that is empty, multi-line, or longer than 200
characters, so what lands in the file is exactly the spoken line.
"""

import os
import sys

# The line itself, in the device's own clipped voice: after
# twenty recalculations it stops pretending and tells the truth.
ENTRY = "Signal lost. I have no idea where you are, and frankly, neither do you."

MAX_CHARS = 200


def validate(text: str) -> None:
    """Gate the entry: one line, non-empty, within the length cap."""
    if not text:
        raise ValueError("entry must not be empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over the {MAX_CHARS} limit")
    text.encode("utf-8")  # raises if not encodable


def main() -> int:
    validate(ENTRY)
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")
    print(f"wrote {len(ENTRY)}-char entry to {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
