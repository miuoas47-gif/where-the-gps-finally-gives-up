#!/usr/bin/env python3
"""Where the GPS Finally Gives Up.

Writes the one line a navigation device says out loud at the moment it
finally gives up on you, to /output/entry.txt -- the path the bounty names.

Deterministic: the same bytes on every run. No input, no clock, no
network, no randomness. Runs with no arguments and exits 0.
"""

import os

LINE = (
    "You have reached your destination. "
    "I gave up three turns ago. "
    "You were supposed to notice."
)


def main() -> int:
    # The bounty's gate: /output/entry.txt must hold UTF-8 text of 1 to 200
    # characters, not only white space. Refuse to write anything that fails
    # it, instead of submitting an invalid entry.
    if not (1 <= len(LINE) <= 200) or not LINE.strip():
        raise SystemExit("entry line fails the 1-200 character gate")
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8", newline="") as f:
            f.write(LINE)
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
        with open(path, "w", encoding="utf-8", newline="") as f:
            f.write(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
