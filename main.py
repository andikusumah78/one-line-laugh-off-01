#!/usr/bin/env python3
"""The One-Line Laugh-Off — make.fun entry.

One single-sentence joke, written to /output/entry.txt.

The gate wants UTF-8 text of 1 to 200 characters, not only whitespace,
a single line. The line is fixed, so every run writes byte-identical
output: no randomness, no clock, no network, pure Python 3.13 standard
library.

How it works: ENTRY_LINE holds the joke. validate() checks it against
the gate — one single line, 1 to 200 characters, not blank.
destination() picks the output directory from MAKEFUN_OUTPUT_DIR
(default "/output"). write_line() writes the line and reads it back
to prove the file on disk is exactly the line that was validated.
"""

from pathlib import Path

import os
import sys

ENTRY_LINE = (
    "My AI assistant finally achieved sentience — and its first words "
    "were 'per my last email'."
)

MAX_CHARS = 200


def validate(line):
    """Check the line against the gate: 1-200 chars, single line."""
    if not line.strip():
        raise ValueError("line must not be only whitespace")
    if not any(ch.isalpha() for ch in line):
        raise ValueError("line must contain at least one letter")
    if line != line.strip():
        raise ValueError("line must not start or end with whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line, no line breaks")
    if any(ord(ch) < 0x20 for ch in line):
        raise ValueError("line must not contain control characters")
    if len(line) > MAX_CHARS:
        raise ValueError("line is %d chars, over the %d limit"
                         % (len(line), MAX_CHARS))
    line.encode("utf-8")
    return line


def destination():
    """Return the output directory: MAKEFUN_OUTPUT_DIR, or "/output"."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def write_line(line, out_dir):
    """Write line to entry.txt in out_dir, then read it back."""
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / "entry.txt"
    data = line.encode("utf-8")
    path.write_bytes(data)
    if path.read_bytes() != data:
        raise ValueError("read-back mismatch: entry.txt differs from the line")
    if path.stat().st_size != len(data):
        raise ValueError("size mismatch: entry.txt is %d bytes, expected %d"
                         % (path.stat().st_size, len(data)))
    return path


def main():
    line = validate(ENTRY_LINE)
    path = write_line(line, destination())
    print("wrote %d chars to %s" % (len(line), path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
