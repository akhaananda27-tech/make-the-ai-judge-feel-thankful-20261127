#!/usr/bin/env python3
"""Write the thank-you text to $MAKEFUN_OUTPUT_DIR/entry.txt.

Reads entry.txt next to this script and copies it to the output directory.
Standard library only; no network.
"""

import os
import sys
from pathlib import Path


def main() -> int:
    source = Path(__file__).resolve().parent / "entry.txt"
    text = source.read_text(encoding="utf-8")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    out_path = Path(out_dir) / "entry.txt"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    # The output is a byte-for-byte copy of entry.txt: 1-1000 chars, UTF-8.
    out_path.write_text(text, encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
