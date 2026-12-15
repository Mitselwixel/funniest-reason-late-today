#!/usr/bin/env python3
"""Write one short, funny reason for running late today to entry.txt.

Standard library only. The output directory is taken from the
MAKEFUN_OUTPUT_DIR environment variable when set, otherwise /output.
"""

import os
from pathlib import Path

LINE = (
    "This morning I told my grandmother I couldn't stay for lunch "
    "and left with soup, a haircut, and a fiancée."
)


def validate(line: str) -> None:
    """Check the entry gate before writing anything."""
    if not line.strip():
        raise ValueError("entry line must not be whitespace-only")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 200:
        raise ValueError("entry must be 1-200 characters")
    line.encode("utf-8")  # raises if not encodable as UTF-8


def main() -> None:
    validate(LINE)
    # The grader reads /output as another user: keep everything we
    # create world-readable from the moment it is made.
    os.umask(0o022)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(LINE + "\n", encoding="utf-8")
    entry_path.chmod(0o644)


if __name__ == "__main__":
    main()
