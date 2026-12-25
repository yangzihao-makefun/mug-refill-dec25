#!/usr/bin/env python3
"""The refill text: an empty mug at 3 PM speaks up.

The mug has watched three meetings, holds only a brown
ring, and knows exactly which lever works on its owner:
guilt, then the promise of being interesting again.
Under 159 characters, one text, deterministic.
"""

import os

LIMIT = 159
LINE = ("3:04 PM. I am down to a brown ring and your "
        "reflection. Refill me and I will make the next "
        "meeting sound 40% smarter. Deal?")


def text():
    assert len(LINE) < LIMIT, len(LINE)
    return LINE


def main():
    target = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(target, exist_ok=True)
    with open(os.path.join(target, "entry.txt"), "w") as handle:
        handle.write(text() + "\n")
    print(text())


if __name__ == "__main__":
    main()

# Second revision Dec 25: 123 characters; the brown ring
# and the reflection do the begging, the deal closes it.
