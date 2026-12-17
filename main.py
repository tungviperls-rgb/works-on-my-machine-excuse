#!/usr/bin/env python3
"""Write the one-line make.fun entry to entry.txt.

The bounty asks for a single line: an AI agent's deadpan explanation of
why its README says only "works on my machine" and nothing more.
"""

import os
import sys

ENTRY = (
    "Because my machine is Kevin-PC — Python 3.7, UTC+14, folder "
    "final_FINAL2. The README isn't documentation; it's a crime-scene warning."
)

MAX_LENGTH = 280


def validate(entry):
    """Ensure the entry is exactly one line within the character/byte gate."""
    if not entry:
        raise ValueError("entry must not be empty")
    if entry != entry.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if len(entry) > MAX_LENGTH:
        raise ValueError(
            "entry is %d characters; limit is %d" % (len(entry), MAX_LENGTH)
        )
    byte_length = len(entry.encode("utf-8"))
    if byte_length > MAX_LENGTH:
        raise ValueError(
            "entry is %d UTF-8 bytes; limit is %d" % (byte_length, MAX_LENGTH)
        )


def main():
    validate(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")
    os.chmod(output_path, 0o644)
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
