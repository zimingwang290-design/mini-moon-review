"""One Line: The Moon's Review of Earth.
"""

import os
from pathlib import Path

MAX_CHARS = 140
ENTRY_TEXT = """Four billion years pulling their tides, and they spent the last century shining laser pointers at my craters. One star, noisy tenants."""


def main() -> None:
    assert 1 <= len(ENTRY_TEXT) <= MAX_CHARS, f"Length {len(ENTRY_TEXT)} out of bounds"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY_TEXT, encoding="utf-8")
    entry_path.chmod(0o644)
    print(len(ENTRY_TEXT))


if __name__ == "__main__":
    main()
