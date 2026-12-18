#!/usr/bin/env python3
"""The text a neglected houseplant would send after a dry week.

It counts what its owner remembered to do instead, then lands the
comparison in one short, wounded sentence.
"""

import os

CHARGES_THIS_WEEK = 14
MAX_CHARS = 160


def complaint() -> str:
    opening = f"You remembered to charge your phone {CHARGES_THIS_WEEK} times this week"
    closing = "I'm a plant, not a screensaver."
    line = f"{opening}; {closing}"
    assert len(line) <= MAX_CHARS, len(line)
    assert line.count("\n") == 0
    assert line == line.strip()
    return line


if __name__ == "__main__":
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as handle:
        handle.write(complaint())
