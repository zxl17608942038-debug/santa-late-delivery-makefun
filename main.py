#!/usr/bin/env python3
"""Santa's Late Delivery Excuse — make.fun one-liner entry."""
import os
from pathlib import Path

TEXT = "Sorry I'm late — your chimney has a 'no soliciting' sign, so I had to file an appeal with the elves' legal department."

assert len(TEXT) <= 140, len(TEXT)
assert "\n" not in TEXT


def main() -> None:
    out_dir = Path(os.getenv("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")
    print(TEXT)


if __name__ == "__main__":
    main()
