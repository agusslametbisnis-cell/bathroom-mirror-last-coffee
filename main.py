#!/usr/bin/env python3
"""The Funniest One-Line Note You'd Stick on a Bathroom Mirror (make.fun).

Writes exactly one line to /output/entry.txt.
"""

import os
from pathlib import Path

LINE = "Morning, love — the last coffee is yours, and so is all my confidence. Spend both wisely."


def main() -> None:
    output = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
