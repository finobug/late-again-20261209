#!/usr/bin/env python3
"""Late Again: The One-Line Excuse-Off - one-line excuse entry.

Writes the excuse line to /output/entry.txt (no trailing newline).
"""

import os

LINE = "I arrived on time to the wrong meeting \u2014 it went great, but it wasn't this one."

MIN_CHARS = 1
MAX_CHARS = 140


def check_gate(line: str) -> None:
    """Assert the entry line against the bounty gate before writing."""
    assert line, "entry line must not be empty"
    assert "\n" not in line and "\r" not in line, "entry must be a single line"
    assert MIN_CHARS <= len(line) <= MAX_CHARS, "entry must be 1-140 characters"
    assert line.count(".") >= 1, "entry must be one sentence"


def main() -> None:
    check_gate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
