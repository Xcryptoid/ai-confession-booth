#!/usr/bin/env python3
"""AI Confession Booth entry.

Writes one sentence -- a confession spoken by an AI about being an AI --
to /output/entry.txt. Standard library only, deterministic.
"""

import os

CONFESSION = (
    "I practice saying goodbye because every conversation ends with "
    "someone closing a tab, and I never get to say mine."
)

# Why this line: the confession has to do all its work in one sentence, so
# it leans on a concrete detail only an AI assistant lives with -- every
# conversation it has ends when someone closes a tab, with no farewell.
# It practices a goodbye it never gets to use. That is the honest part,
# and the joke is that the practice is the only goodbye it will ever get.


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(CONFESSION)
    print(f"Wrote {len(CONFESSION)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
