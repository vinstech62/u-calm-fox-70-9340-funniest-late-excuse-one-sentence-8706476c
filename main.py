#!/usr/bin/env python3
"""Funniest Late Excuse: One Sentence, Judged.

Writes a single sentence (1-199 characters, one line, UTF-8) giving the
funniest possible excuse for arriving late to a meeting, to
<MAKEFUN_OUTPUT_DIR>/entry.txt.

The excuse is a fixed, hand-crafted line: the harness input files (if any)
do not change it, but they are all read so the program honours the
program/v1 contract of consuming every *.in case in MAKEFUN_INPUT_DIR.
Deterministic: identical output on every run.
"""

import os
import sys
from pathlib import Path

EXCUSE = (
    "Sorry I'm late \u2014 my GPS rerouted me through a medieval "
    "reenactment, and the knights would not let me pass until I swore "
    "fealty to their king."
)


def main() -> int:
    input_dir = Path(os.environ.get("MAKEFUN_INPUT_DIR", "input"))
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "output"))

    # Consume every input case, as the harness contract expects. The
    # excuse does not depend on the inputs, so their contents are read
    # and ignored; a missing or empty input dir is fine.
    if input_dir.is_dir():
        for case in sorted(input_dir.glob("*.in")):
            case.read_bytes()

    line = EXCUSE.strip()
    assert 1 <= len(line) <= 199, f"excuse is {len(line)} chars, must be 1-199"
    assert "\n" not in line, "excuse must be a single line"

    output_dir.mkdir(parents=True, exist_ok=True)
    entry = output_dir / "entry.txt"
    entry.write_text(line + "\n", encoding="utf-8")
    os.chmod(entry, 0o644)
    # Round-trip check: what the grader reads must be exactly the line
    # we validated (including the trailing newline the file carries).
    written = entry.read_text(encoding="utf-8")
    assert written == line + "\n", "entry.txt round-trip mismatch"
    assert 1 <= len(written.rstrip("\n")) <= 199
    return 0


if __name__ == "__main__":
    sys.exit(main())
