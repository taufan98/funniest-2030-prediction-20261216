#!/usr/bin/env python3
"""Write the funniest 2030 prediction one-line entry.

Deterministic and offline: the same 121-character line is written on every
run, with no trailing newline, to ``$MAKEFUN_OUTPUT_DIR/entry.txt``
(falling back to ``/output/entry.txt``). Standard library only.
"""

import os
from pathlib import Path

LINE = (
    "By 2030, grandma will video-call from her fridge, "
    "and the fridge will politely remind her she's already holding the milk."
)

# Bounty rules: a single line of at most 160 characters.
MAX_CHARS = 160


def validate(line: str) -> str:
    """Return `line` unchanged, or raise if it breaks the bounty rules.

    Guards against a future edit accidentally shipping a line that is
    empty, multi-line, padded with surrounding whitespace, or over the
    160-character limit (which would be rejected / truncated by judges).
    """
    if not line or line != line.strip():
        raise ValueError("prediction must be non-empty with no padding")
    if "\n" in line or "\r" in line:
        raise ValueError("prediction must be exactly one line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"prediction is {len(line)} chars, limit is {MAX_CHARS}"
        )
    return line


def write_atomically(target: Path, text: str) -> None:
    """Write `text` to `target` via a temp file in the same directory.

    A crash mid-write can then never leave a truncated entry.txt behind:
    readers either see the previous file or the complete new one.
    """
    tmp = target.with_name(target.name + ".tmp")
    tmp.write_text(text, encoding="utf-8")
    os.replace(tmp, target)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    write_atomically(output_dir / "entry.txt", validate(LINE))


if __name__ == "__main__":
    main()
