#!/usr/bin/env python3
"""Phone Dies at 1%: One-Line Joke Contest — make.fun entry.

Writes one funny line about the moment a phone dies at 1% battery to
/output/entry.txt. Deterministic: the same bytes on every run, stdlib only.

The line (96 characters, one line, UTF-8 — gate is 1-140):
    I spent my last 1% turning off your 6 a.m. alarm. Sleep in. Your boss will understand. He won't.
"""

import os

LINE = "I spent my last 1% turning off your 6 a.m. alarm. Sleep in. Your boss will understand. He won't."


def main() -> None:
    assert 1 <= len(LINE) <= 140, "entry must be 1-140 characters"
    assert LINE.strip(), "entry must not be only whitespace"
    assert "\n" not in LINE, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
