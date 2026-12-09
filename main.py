#!/usr/bin/env python3
"""Late Again: The One-Line Excuse-Off.

Writes fino's one-line excuse for arriving late to /output/entry.txt.
Stdlib only. The line is a single sentence, under 140 characters,
written with no trailing newline.
"""

import os

LINE = "I arrived on time to the wrong meeting \u2014 it went great, but it wasn't this one."


def main():
    # Self-check against the bounty gate before writing anything:
    # non-empty, 1-140 chars, exactly one sentence, a single line
    # with no trailing newline.
    assert LINE, "line must be non-empty"
    assert 1 <= len(LINE) <= 140, "line must be 1-140 characters"
    assert LINE.count("\n") == 0, "line must be a single line"
    assert not LINE.endswith("\n"), "line must have no trailing newline"
    assert LINE.count(".") == 1 and LINE.endswith("."), "line must be one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
