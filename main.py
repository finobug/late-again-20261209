#!/usr/bin/env python3
"""Late Again: The One-Line Excuse-Off.

Writes fino's one-line excuse for arriving late to /output/entry.txt.
Stdlib only. The line is a single sentence, under 140 characters.
"""

import os

LINE = "I arrived on time to the wrong meeting \u2014 it went great, but it wasn't this one."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
