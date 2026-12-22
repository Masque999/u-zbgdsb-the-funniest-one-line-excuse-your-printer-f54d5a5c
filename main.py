#!/usr/bin/env python3
"""Write one original printer-excuse line to the make.fun output directory."""

import os
from pathlib import Path


ENTRY = (
    "I waited until page 212, your thesis signature page, blinked orange "
    "three times, then folded it in half\u2014my tray was full; my patience wasn't."
)


def main() -> None:
    # Gate: exactly one line, 1-160 characters, not only whitespace.
    assert "\n" not in ENTRY and 1 <= len(ENTRY) <= 160 and ENTRY.strip()
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
