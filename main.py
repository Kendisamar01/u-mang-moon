from __future__ import annotations

import os
from pathlib import Path
import unicodedata

ENTRY = "I've heard every wish, every howl, every 2 a.m. promise to sleep early. The eclipse was me looking away."

DEFAULT_OUTPUT_DIR = Path("/output")


LINE_BREAKS = frozenset("\n\r\v\f\x1c\x1d\x1e\x85\u2028\u2029")


def validated_entry(line: str) -> bytes:
    if not 1 <= len(line) <= 240:
        raise ValueError("entry must be 1 to 240 characters")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    if any(unicodedata.category(char) == "Cc" for char in line):
        raise ValueError("entry must not contain control characters")
    if any(char in LINE_BREAKS for char in line):
        raise ValueError("entry must be a single line")
    return line.encode("utf-8")


def main() -> None:
    data = validated_entry(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", str(DEFAULT_OUTPUT_DIR)))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    if output_path.exists():
        output_path.unlink()
    output_path.write_bytes(data)


if __name__ == "__main__":
    main()
