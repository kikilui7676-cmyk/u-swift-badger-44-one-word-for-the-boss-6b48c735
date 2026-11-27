#!/usr/bin/env python3
"""One Word for the Boss.

Writes the entry — exactly one word describing the boss — to
$MAKEFUN_OUTPUT_DIR/entry.txt. The word is the whole entry: no phrase,
no caption, no explanation.
"""

import os
import sys
from pathlib import Path

ENTRY = "Teflon"


def validate_entry(word: str) -> None:
    """The bounty takes exactly one word, up to 30 characters."""
    if not word or len(word) > 30 or any(ch.isspace() for ch in word):
        raise ValueError(f"entry must be a single word of at most 30 characters: {word!r}")


def main() -> int:
    validate_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    out_path = Path(out_dir) / "entry.txt"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")
    print(f"wrote {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
