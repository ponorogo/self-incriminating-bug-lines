#!/usr/bin/env python3
"""Write one self-incriminating bug-report subject line to entry.txt."""

import os
from pathlib import Path

# Editor's sharpening: the cardboard box makes the doorbell's
# "delivered package" verdict inevitable rather than random, and
# gives the reader one absurd picture — a grown person crawling
# home inside a box. "Again" and the present-tense "crawl" make it
# a habit, the dash keeps it deadpan (no "because" explaining the
# joke), and the disproportionate motive — dodging a chat with the
# neighbor — lands as the turn in the last few words. The reporter
# states all of this as if the doorbell were the problem.
LINE = (
    "Bug: my doorbell announced me as a delivered package again "
    "— I crawl home in a cardboard box to avoid chatting with my neighbor"
)


def main() -> None:
    # The sealed gate accepts 1-200 characters of UTF-8 text; fail loudly
    # here rather than submitting an invalid entry.
    if not 1 <= len(LINE) <= 200 or not LINE.strip():
        raise ValueError(f"entry must be 1-200 characters, got {len(LINE)}")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    # Write atomically so a reader never sees a half-written line.
    tmp = output_dir / ".entry.txt.tmp"
    tmp.write_text(LINE + "\n", encoding="utf-8")
    tmp.replace(target)
    print(target)


if __name__ == "__main__":
    main()
