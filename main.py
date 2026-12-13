"""Write the bathroom-mirror one-liner (1-140 chars) to the entry file."""

import os
from pathlib import Path

NOTE = "Morning, love — the last coffee is yours, and so is all my confidence. Spend both wisely."


def main() -> None:
    if not 1 <= len(NOTE) <= 140:
        raise ValueError(f"note must be 1-140 characters, got {len(NOTE)}")
    output = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(NOTE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
