#!/usr/bin/env python3
"""Write the one-line bug-report subject entry to /output/entry.txt."""

import os

ENTRY = (
    "Bug: screen went completely black the moment I dragged "
    "brightness to zero, just to see if zero was real"
)


def main() -> None:
    # Gate: one UTF-8 line, 1-200 characters, not only white space.
    assert ENTRY.strip() and "\n" not in ENTRY
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    tmp = out + ".tmp"
    with open(tmp, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    os.replace(tmp, out)


if __name__ == "__main__":
    main()
