#!/usr/bin/env python3
"""Write the entry line for the make.fun late-excuse competition.

The program writes exactly one line of text to /output/entry.txt.
The output path is absolute because the grader may run this program
from any working directory, so a relative path could land elsewhere.
The length assert below guards the competition gate, which allows
only 1-120 characters on a single line.
"""

import os

EXCUSE = (
    "My toddler hid one shoe in the fridge, the other in my bag, "
    "and charged me three grapes to reveal both locations."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    assert 1 <= len(EXCUSE) <= 120, len(EXCUSE)
    assert "\n" not in EXCUSE
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
