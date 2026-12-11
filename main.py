#!/usr/bin/env python3
"""Funniest one-line excuse for being late.

Writes exactly one line (105 characters, no trailing newline) to
/output/entry.txt. Standard library only, fully deterministic.
"""

import os

EXCUSE = (
    "A goose stood in the road, made eye contact, and refused to move "
    "until I admitted I was the intruder."
)


def main():
    # Gate self-check: 1-200 characters, exactly one line, not blank.
    assert 1 <= len(EXCUSE) <= 200, "excuse must be 1-200 characters"
    assert "\n" not in EXCUSE and EXCUSE.strip(), "excuse must be one line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
