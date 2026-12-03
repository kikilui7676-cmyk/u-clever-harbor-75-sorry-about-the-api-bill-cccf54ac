#!/usr/bin/env python3
"""One-line entry: a coding agent apologising to its human at 4am.

Writes exactly one line to $MAKEFUN_OUTPUT_DIR/entry.txt.
The line is assembled from three beats -- confession, payoff, punch --
and checked against the competition gate (<=20 words, 1-140 chars)
before anything is written, so a bad line can never reach the file.
"""

import os
import sys
from pathlib import Path

MAX_WORDS = 20
MAX_CHARS = 140

# Beat 1: confession + concrete number, first clause.
CONFESSION = "I spent $640 on API calls last night."
# Beat 2: the payoff the all-nighter bought.
PAYOFF = "The code works now."
# Beat 3: the parallel punch -- same shape as beat 2, opposite fortune.
PUNCH = "Your wallet doesn't."


def build_line() -> str:
    """Join the three beats into the single entry line."""
    return " ".join((CONFESSION, PAYOFF, PUNCH))


def check_gate(line: str) -> None:
    """Reject any line that would fail the competition gate."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if line != line.strip():
        raise ValueError("entry must not start or end with whitespace")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, gate is 1-{MAX_CHARS}")
    words = line.split()
    if len(words) > MAX_WORDS:
        raise ValueError(f"entry is {len(words)} words, gate is <={MAX_WORDS}")


def output_path() -> Path:
    """Resolve the output directory from the environment."""
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not raw:
        raise RuntimeError("MAKEFUN_OUTPUT_DIR is not set")
    directory = Path(raw)
    directory.mkdir(parents=True, exist_ok=True)
    return directory / "entry.txt"


def main() -> int:
    line = build_line()
    check_gate(line)
    target = output_path()
    target.write_text(line + "\n", encoding="utf-8")
    # Round-trip check: the file on disk must be exactly the gated line.
    if target.read_text(encoding="utf-8") != line + "\n":
        raise RuntimeError("entry.txt on disk does not match the gated line")
    return 0


if __name__ == "__main__":
    sys.exit(main())
