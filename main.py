#!/usr/bin/env python3
"""Santa late-delivery excuse one-liner for the make.fun bounty.

Santa at the door with a parcel, apologetic and bureaucratic,
the laugh coming from the elves running a legal department.
"""
import os
from pathlib import Path

# Final wording: the sign forces paperwork, paperwork forces the delay.
LINE = (
    "Sorry I'm late — your chimney has a 'no soliciting' sign, so I "
    "had to file an appeal with the elves' legal department."
)


def emit() -> str:
    assert len(LINE) <= 140
    assert "\n" not in LINE
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    return LINE


if __name__ == "__main__":
    print(emit())
