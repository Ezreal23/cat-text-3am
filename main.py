#!/usr/bin/env python3
"""Write the funniest one-line text from a cat at 3 A.M."""

import os
from pathlib import Path

LINE = (
    "I left half the hallway moth on your pillow. "
    "The other half is pending your performance review."
)


def main() -> None:
    assert 1 <= len(LINE) <= 120, f"line must be 1-120 chars, got {len(LINE)}"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
