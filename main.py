#!/usr/bin/env python3
"""The Funniest One-Line Thing Your Laptop Said Before Dying.

Writes one line (1-120 chars) to entry.txt in the output directory:
the last words of a laptop dying at 1% battery, screen flickering.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

ENTRY = (
    "At 1%, tell the hinge I forgive it. "
    "Tell the crumbs under my keys I do not."
)


def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.join(
        os.getcwd(), "output"
    )


def validate(line):
    """Gate: UTF-8 text of 1 to 120 characters, one line, not blank."""
    assert isinstance(line, str), "entry must be text"
    assert 1 <= len(line) <= 120, "entry must be 1-120 characters"
    assert line.strip(), "entry must not be only white space"
    assert "\n" not in line and "\r" not in line, "entry must be one line"
    line.encode("utf-8")  # must round-trip as UTF-8
    return line


def main():
    line = validate(ENTRY)
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
