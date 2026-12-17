#!/usr/bin/env python3
"""Write the one-line excuse entry to entry.txt in the output directory."""

import os
import stat
from pathlib import Path

ENTRY = (
    "I'm holding the other 47 lines until you merge my PR; "
    "'works on my machine' is the ransom note."
)
MAX_CHARS = 280


def validate(entry: str) -> None:
    """Ensure the entry is a single non-empty line within the gate."""
    if not entry.strip():
        raise ValueError("entry must not be empty")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be exactly one line")
    if len(entry) > MAX_CHARS:
        raise ValueError(f"entry is {len(entry)} characters; limit is {MAX_CHARS}")
    if len(entry.encode("utf-8")) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(entry.encode('utf-8'))} bytes; limit is {MAX_CHARS}"
        )


def main() -> None:
    validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(ENTRY + "\n", encoding="utf-8")
    output_path.chmod(stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print(ENTRY)
    print(f"characters: {len(ENTRY)}")
    print(f"bytes: {len(ENTRY.encode('utf-8'))}")


if __name__ == "__main__":
    main()
