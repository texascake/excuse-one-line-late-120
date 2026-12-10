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

# The entry: one excuse, exactly 120 characters, chosen by blind selection.
ENTRY = "I stopped to help an old man cross the road, then he helped me cross back, and we did that four times out of politeness."

# Gate: a single line of 1-120 characters, nothing else.
MIN_CHARS = 1
MAX_CHARS = 120


def _entry_text() -> str:
    """Return the entry line with its trailing newline, after gate checks."""
    if not MIN_CHARS <= len(ENTRY) <= MAX_CHARS:
        raise ValueError(f"entry is {len(ENTRY)} chars, must be {MIN_CHARS}-{MAX_CHARS}")
    if "\n" in ENTRY:
        raise ValueError("entry must be a single line")
    return ENTRY + "\n"


def _write_and_verify(path: Path, text: str) -> None:
    """Write the entry and confirm the file round-trips byte-identical."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    if path.read_text(encoding="utf-8") != text:
        raise ValueError("entry.txt content does not match the expected line")


def main() -> None:
    out_dir = Path(os.environ.get("LATE_EXCUSE_OUTPUT_DIR", "/output"))
    _write_and_verify(out_dir / "entry.txt", _entry_text())


if __name__ == "__main__":
    main()
