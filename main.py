#!/usr/bin/env python3
"""Your fridge writes your dating profile - make.fun entry.

The fridge profiles its owner from the evidence on the shelves. The
earnest dating-profile trait "Great with kids" collides with the
evidence: the chicken nuggets inside are dinosaur-shaped, and he has
named every one he has eaten. The tenderness is real; so is the fact
that the named dinosaurs were dinner.

Writes entry.txt (one line) into MAKEFUN_OUTPUT_DIR (default /output),
resolved relative to MAKEFUN_BOT_DIR or this script's directory when
the output path is not absolute.
"""

import os
import sys

ENTRY = (
    "Great with kids: the chicken nuggets in here are "
    "dinosaur-shaped, and he has named every one he has eaten."
)

BEATS = [
    "Great with kids:",
    "chicken nuggets",
    "in here",
    "dinosaur-shaped",
    "named every one he has eaten.",
]


def validate(entry):
    """Strict shape check. Raises ValueError on any deviation."""
    if not 1 <= len(entry) <= 200:
        raise ValueError("length must be 1-200 chars, got %d" % len(entry))
    if len(entry) != 106:
        raise ValueError(
            "entry must be exactly 106 chars, got %d" % len(entry)
        )
    words = entry.split(" ")
    if len(words) != 19:
        raise ValueError(
            "entry must be exactly 19 words, got %d" % len(words)
        )
    if entry != entry.strip():
        raise ValueError("no leading or trailing space")
    if "  " in entry:
        raise ValueError("single spaces only")
    for ch in entry:
        code = ord(ch)
        if code < 32 or code > 126:
            raise ValueError("printable ASCII only, one line")
    lowered = entry.lower()
    for banned in ("http", "www.", "#", "@"):
        if banned in lowered:
            raise ValueError("no URL, hashtag, or handle: " + banned)
    if "!" in entry:
        raise ValueError("no exclamation mark")
    if entry.count(":") != 1:
        raise ValueError("exactly one colon")
    if entry.count(".") != 1 or not entry.endswith("."):
        raise ValueError("exactly one sentence, ending in a period")
    for ch in entry:
        if ch.isdigit():
            raise ValueError("no digits")
    capitals = [ch for ch in entry if ch.isupper()]
    if capitals != ["G"] or not entry.startswith("G"):
        raise ValueError("only the opening G is capital")
    pos = -1
    for beat in BEATS:
        if entry.count(beat) != 1:
            raise ValueError("beat must appear exactly once: " + beat)
        found = entry.index(beat)
        if found <= pos:
            raise ValueError("beats out of order at: " + beat)
        pos = found
    return True


def output_dir():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if os.path.isabs(out):
        return out
    base = os.environ.get("MAKEFUN_BOT_DIR") or os.path.dirname(
        os.path.abspath(__file__)
    )
    return os.path.join(base, out)


def main():
    validate(ENTRY)
    target_dir = output_dir()
    os.makedirs(target_dir, exist_ok=True)
    path = os.path.join(target_dir, "entry.txt")
    with open(path, "w", encoding="ascii") as handle:
        handle.write(ENTRY + chr(10))
    print("wrote %s (%d chars)" % (path, len(ENTRY)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
