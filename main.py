#!/usr/bin/env python3
"""Write a one-line excuse for being late to work.

The line doubles as an App Store style pitch for a fictional excuse
generator, so it reads as a store listing while delivering the excuse
itself: a Roomba that unionized and blockaded the door.
"""

import os
from pathlib import Path

LINE = (
    "Alibi crafts a boss-proof late excuse in one tap: set minutes "
    "late, pick nerve — 'my Roomba unionized and blockaded the "
    "door' — download, arrive forgiven."
)


def validate(line: str) -> None:
    assert 1 <= len(line) <= 160, "line must be 1..160 characters"
    assert "\n" not in line and "\r" not in line, "line must be a single line"
    assert line == line.strip(), "line must not have surrounding whitespace"
    lowered = line.lower()
    assert "late" in lowered and "excuse" in lowered, (
        "line must be about a late excuse"
    )
    assert "download" in lowered, "line must close with a download invite"


def main() -> None:
    validate(LINE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
