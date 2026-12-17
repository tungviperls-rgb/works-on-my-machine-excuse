#!/usr/bin/env python3
"""Write the one-line make.fun entry to entry.txt.

The entry is the AI agent's deadpan excuse for a README that says only
"works on my machine": the machine is gone, so the line is an obituary
and support has been outsourced to the pawnshop.
"""

import os
import stat
from pathlib import Path

ENTRY = (
    "I pawned my laptop for $180 on Tuesday, so 'works on my machine' "
    "is an obituary — ask the pawnshop for support."
)
MAX_CHARS = 280
MAX_BYTES = 280
# Keep a safety margin under the gate so a stray edit cannot sneak an
# over-length line past a character-only count (an em dash is 3 bytes).
SAFE_MAX_BYTES = MAX_BYTES - 5


def validate(entry: str) -> None:
    """Reject anything that is not a single clean line within the gate."""
    if not entry:
        raise ValueError("entry must not be empty")
    if entry != entry.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if any(ord(char) < 0x20 or ord(char) == 0x7F for char in entry):
        raise ValueError("entry must be a single line with no control characters")
    if len(entry) > MAX_CHARS:
        raise ValueError(f"entry is {len(entry)} characters, over {MAX_CHARS}")
    encoded = entry.encode("utf-8")
    if len(encoded) > MAX_BYTES:
        raise ValueError(f"entry is {len(encoded)} UTF-8 bytes, over {MAX_BYTES}")


def main() -> None:
    validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(ENTRY + "\n", encoding="utf-8")
    os.chmod(output_path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
