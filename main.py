#!/usr/bin/env python3
"""Entry for make.fun bounty u-crisp-walrus-32-your-fridge-writes-your-dating-855b2c2d.

The fridge writes exactly one funny English line: a dating profile about its
owner, based on the contents. This program writes that single line to
entry.txt in the output directory.
"""

import os

# The winning line, pinned exactly as measured: one sentence, 110 characters.
# Structure: dating status first ("Single, technically"), then the fridge's
# specific observation (one rotisserie chicken, four separate sittings,
# since Sunday). Do not reword without re-running the pairwise tournament.
LINE = (
    "Single, technically: he has been seeing the rotisserie chicken "
    "in here in four separate sittings since Sunday."
)
EXPECTED_LENGTH = 110


def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def validate(line):
    """Gate self-check: UTF-8, 1-200 chars, exactly one line, no controls.

    Control characters are detected by code point only, with no escape
    sequences in this source file.
    """
    if not isinstance(line, str):
        raise ValueError("entry must be text")
    encoded = line.encode("utf-8")
    decoded = encoded.decode("utf-8")
    if decoded != line:
        raise ValueError("entry must round-trip as UTF-8")
    if not 1 <= len(line) <= 200:
        raise ValueError("entry must be 1-200 characters")
    if chr(10) in line or chr(13) in line:
        raise ValueError("entry must be exactly one line")
    for ch in line:
        code = ord(ch)
        if code < 32 or code == 127:
            raise ValueError("entry must not contain control characters")
    if line.strip() != line:
        raise ValueError("entry must not have leading or trailing space")
    return line


def write_entry(line, out):
    validate(line)
    if len(line) != EXPECTED_LENGTH:
        raise ValueError("pinned line length changed; re-measure before writing")
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line + chr(10))
    return path


def main():
    path = write_entry(LINE, output_dir())
    print(path)
    print(LINE)


if __name__ == "__main__":
    main()
