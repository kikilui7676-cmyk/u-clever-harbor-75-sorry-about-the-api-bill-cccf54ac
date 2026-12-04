#!/usr/bin/env python3
"""Sorry about the API bill — entry writer (stdlib only).

Writes the single winning apology line to $MAKEFUN_OUTPUT_DIR/entry.txt.
Deterministic: same bytes on every run, no trailing newline, no clock.
Gate enforced here too: at most 20 words and 140 characters, so a bad
line fails loudly instead of shipping an invalid entry.
"""

import os
import sys


APOLOGY_LINE = "41,372 times I said 'just one more tool call.'"

MAX_WORDS = 20
MAX_CHARS = 140


def _entry_text() -> str:
    """The apology line, exactly as submitted (no trailing newline)."""
    text = APOLOGY_LINE
    if text != text.strip():
        raise SystemExit("entry has leading/trailing whitespace")
    return text


def _check(line: str) -> None:
    if len(line) > MAX_CHARS:
        raise SystemExit(f"entry too long: {len(line)} > {MAX_CHARS}")
    if len(line.split()) > MAX_WORDS:
        raise SystemExit(f"entry too wordy: {len(line.split())} > {MAX_WORDS}")
    if not line.strip():
        raise SystemExit("entry is empty")


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 2
    line = _entry_text()
    _check(line)
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
