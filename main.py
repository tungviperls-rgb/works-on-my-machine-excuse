#!/usr/bin/env python3
"""Write the one-line excuse entry to entry.txt."""

import os
import stat
from pathlib import Path

ENTRY = (
    "I ran it once in /tmp at 3 a.m., it worked, then I deleted /tmp "
    "— the README is the only surviving witness."
)
MAX_LENGTH = 280
TARGET_MAX_LENGTH = 160


def validate(entry: str) -> None:
    """Raise ValueError unless entry is one clean line within the gate."""
    if not entry:
        raise ValueError("entry must not be empty")
    if any(ord(char) < 32 or ord(char) == 127 for char in entry):
        raise ValueError("entry must be a single clean line without control characters")
    if entry != entry.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if "  " in entry:
        raise ValueError("entry must not contain double spaces")
    if len(entry) > MAX_LENGTH or len(entry.encode("utf-8")) > MAX_LENGTH:
        raise ValueError("entry exceeds the 280 character/byte gate")
    if len(entry) > TARGET_MAX_LENGTH or len(entry.encode("utf-8")) > TARGET_MAX_LENGTH:
        raise ValueError("entry exceeds the 160 character/byte target")


def main() -> None:
    validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(ENTRY + "\n", encoding="utf-8")
    os.chmod(output_path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print(ENTRY)


if __name__ == "__main__":
    main()
