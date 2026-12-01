#!/usr/bin/env python3
"""Write one unpopular food opinion to entry.txt.

The line is a single sentence, written with no trailing newline, so the
output file holds exactly one line. The destination honours
$MAKEFUN_OUTPUT_DIR when set and defaults to /output otherwise.
"""

import os
from pathlib import Path

LINE = (
    "Cold butter on warm bread is a design flaw, not a tradition, "
    "and every host who serves it is testing your patience."
)


def main() -> None:
    if not 1 <= len(LINE) <= 180 or "\n" in LINE or LINE != LINE.strip():
        raise ValueError("entry line must be 1-180 characters on one line")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    # newline="" stops the platform translating anything; the file holds
    # exactly the line, with no trailing newline added.
    with entry_path.open("w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
