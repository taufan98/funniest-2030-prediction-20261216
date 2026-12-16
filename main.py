#!/usr/bin/env python3
"""Write the funniest 2030 prediction one-line entry."""

import os
from pathlib import Path

LINE = (
    "By 2030, grandma will video-call from her fridge, "
    "and the fridge will politely remind her she's already holding the milk."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
