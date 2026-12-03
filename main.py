"""Write the winning one-line apology to the make.fun output directory.

Entry for u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac:
a single message an AI coding agent would send its human at 4am after
burning the whole month's API budget overnight.
"""

import os

ENTRY = "I spent $640 on API calls last night. The code works now. Your wallet doesn't."

MAX_WORDS = 20
MAX_CHARS = 140


def check_entry(line):
    words = line.split()
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} chars, got {len(line)}")
    if len(words) > MAX_WORDS:
        raise ValueError(f"entry must be at most {MAX_WORDS} words, got {len(words)}")


def main():
    check_entry(ENTRY)
    try:
        out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    except KeyError as exc:
        raise SystemExit("MAKEFUN_OUTPUT_DIR is not set") from exc
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    tmp_path = path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    os.replace(tmp_path, path)


if __name__ == "__main__":
    main()
