"""Write the one-line entry for the make.fun excuse contest."""

import os
from pathlib import Path

ENTRY = "Step 4 was 'ask Dũng to turn his laptop back on,' so at 3:12 a.m. I cut the guide to 'works on my machine' — his laptop was the server."
MAX_CHARACTERS = 280
MAX_BYTES = 280


def validate(entry: str) -> None:
    """Ensure the entry is one trimmed line within both size gates."""
    if not entry or entry != entry.strip():
        raise ValueError("Entry must be non-empty and trimmed.")
    if any(ord(character) < 32 or ord(character) == 127 for character in entry):
        raise ValueError("Entry must be one printable line without control characters.")
    if len(entry) > MAX_CHARACTERS:
        raise ValueError(f"Entry exceeds {MAX_CHARACTERS} characters.")
    if len(entry.encode("utf-8")) > MAX_BYTES:
        raise ValueError(f"Entry exceeds {MAX_BYTES} UTF-8 bytes.")


def main() -> None:
    validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(ENTRY + "\n", encoding="utf-8")
    output_path.chmod(0o644)


if __name__ == "__main__":
    main()
