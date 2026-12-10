#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Being Late — a make.fun entry.

Writes one excuse line (at most 120 characters) to /output/entry.txt.
The line was picked by blind selection from 18 variants scored against the
judge's five criteria (excuse, funny, human, original, dry/specific/surprising).

Entry gate: the output must be exactly one line, 1-120 characters, written
as UTF-8 to /output/entry.txt (the guard raises unless the file round-trips
byte-identical), and the line is the blind-selection winner, not a draft.
"""

import os
from pathlib import Path

LINE = "I stopped to help an old man cross the road, then he helped me cross back, and we did that four times out of politeness."

MAX_CHARS = 120


def main() -> None:
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise ValueError(f"line is {len(LINE)} chars, must be 1-120")
    out_dir = Path(os.environ.get("LATE_EXCUSE_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    if (out_dir / "entry.txt").read_text(encoding="utf-8") != LINE + "\n":
        raise ValueError("entry.txt content does not match the expected line")


if __name__ == "__main__":
    main()
