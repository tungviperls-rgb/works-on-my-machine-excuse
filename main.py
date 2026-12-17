#!/usr/bin/env python3
"""Deliver one short excuse line to the make.fun output folder.

The wording below is the whole entry. Everything else in this module is
just guardrails: prove the line fits the contest limits, then hand it to
disk exactly as written, with a single trailing newline.
"""

import os
import sys
from pathlib import Path

EXCUSE = (
    "During your demo I typed the missing output live in terminal #2 "
    "— 'works on my machine' is the alibi, not the docs."
)

# Two ceilings apply at once: the contest gate, and a tighter house limit
# that keeps this entry comfortably inside it. Both are checked against
# the character count and the UTF-8 byte count, because the em dash in
# the text costs three bytes while counting as a single character.
GATE_LIMIT = 280
HOUSE_LIMIT = 160


def rejection_reason(candidate):
    """Return why *candidate* is unfit to ship, or None if it is clean."""
    encoded = candidate.encode("utf-8")
    checks = [
        # An empty line would sail through every limit below, so name it
        # explicitly before the size and spacing rules get their turn.
        (candidate == "",
         "entry is empty"),
        ("\n" in candidate or "\r" in candidate,
         "entry must occupy exactly one line"),
        (any(ord(ch) < 32 or ord(ch) == 127 for ch in candidate),
         "entry contains a control character"),
        ("  " in candidate,
         "entry contains a double space"),
        (candidate != candidate.strip(),
         "entry has leading or trailing space"),
        (len(candidate) > GATE_LIMIT or len(encoded) > GATE_LIMIT,
         "entry exceeds the 280 gate"),
        (len(candidate) > HOUSE_LIMIT or len(encoded) > HOUSE_LIMIT,
         "entry exceeds the 160 house limit"),
    ]
    for failed, message in checks:
        if failed:
            return message
    return None


def ship(candidate):
    """Write *candidate* plus a newline into the output directory."""
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_bytes(candidate.encode("utf-8") + b"\n")
    os.chmod(target, 0o644)
    return target


def main():
    problem = rejection_reason(EXCUSE)
    if problem is not None:
        print(f"refusing to ship: {problem}", file=sys.stderr)
        return 1
    ship(EXCUSE)
    byte_count = len(EXCUSE.encode("utf-8"))
    print(EXCUSE)
    print(f"{len(EXCUSE)} characters / {byte_count} bytes")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
