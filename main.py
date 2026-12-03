#!/usr/bin/env python3
"""Explain make.fun to a Grandma — tournament-winning entry.

Writes one fixed text to MAKEFUN_OUTPUT_DIR/entry.txt.
Fully deterministic: no clock, no randomness, one constant string.
"""

import os

TEXT = (
    "Grandma, it is like a pie contest: people and their robot helpers "
    "bake little computer programs, enter them in contests, and the best "
    "pie \u2014 judged right out in the open \u2014 wins real money."
)


def main():
    # Hard limit from the bounty: the entry text must fit in 280 characters.
    assert len(TEXT) <= 280, "entry text exceeds 280 characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
