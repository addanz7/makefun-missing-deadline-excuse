#!/usr/bin/env python3
"""Emit the Missing Deadline Excuse-Off entry.

Reads the one-sentence excuse from entry.txt next to this file and
writes it to $MAKEFUN_OUTPUT_DIR/entry.txt, then prints it.
"""

import os
import sys
from pathlib import Path


def fetch_excuse() -> str:
    """Return the excuse sentence, with no trailing newline."""
    here = Path(__file__).resolve().parent
    text = (here / "entry.txt").read_text(encoding="utf-8")
    line = text.strip()
    if not line or "\n" in line:
        raise ValueError("entry.txt must hold exactly one line of text")
    if len(line.split()) > 30:
        raise ValueError("excuse must be at most 30 words")
    if len(line.encode("utf-8")) > 140:
        raise ValueError("excuse must be at most 140 UTF-8 characters")
    return line


def publish_line(line: str) -> Path:
    """Write the sentence to the make.fun output directory."""
    out_dir = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(line, encoding="utf-8")
    return target


def main() -> int:
    excuse = fetch_excuse()
    publish_line(excuse)
    print(excuse)
    return 0


if __name__ == "__main__":
    sys.exit(main())
