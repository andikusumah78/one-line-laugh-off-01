#!/usr/bin/env python3
"""One-line laugh-off entry for make.fun.

The program carries a single joke and drops it into /output/entry.txt
so the house judge can read it. Nothing here reaches the network,
nothing rolls dice, nothing reads the clock: run it twice and the
bytes on disk come out exactly the same.
"""

import os
import sys
from pathlib import Path

JOKE = "My AI assistant finally achieved sentience — and its first words were 'per my last email'."

LIMIT = 200


def check_line(text):
    """Refuse anything the gate would refuse, before anything is written."""
    stripped = text.strip()
    if text != stripped:
        raise ValueError("joke must not pad itself with spaces")
    if not stripped:
        raise ValueError("joke must not be empty")
    if len(text) > LIMIT:
        raise ValueError("joke runs %d characters; the gate allows %d" % (len(text), LIMIT))
    if "\n" in text or "\r" in text:
        raise ValueError("joke must stay on one line")
    if any(ord(ch) < 32 for ch in text):
        raise ValueError("joke must not smuggle in control characters")
    if not any(ch.isalpha() for ch in text):
        raise ValueError("joke needs at least one letter")
    text.encode("utf-8")
    return text


def out_dir():
    """Where the entry goes: MAKEFUN_OUTPUT_DIR, else /output."""
    return Path(os.getenv("MAKEFUN_OUTPUT_DIR") or "/output")


def emit(text, folder):
    """Write the line, then read it back and compare byte for byte."""
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    blob = text.encode("utf-8")
    target.write_bytes(blob)
    back = target.read_bytes()
    if back != blob:
        raise ValueError("read-back differs from the joke")
    return target


def run():
    line = check_line(JOKE)
    target = emit(line, out_dir())
    print("wrote %d characters to %s" % (len(line), target))
    return 0


if __name__ == "__main__":
    sys.exit(run())
