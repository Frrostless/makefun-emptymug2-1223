#!/usr/bin/env python3
import os
from pathlib import Path

TITLE = "Performance Review Is Just a Coffee Ring"
ENTRY = "3 PM check-in: empty since 11, and my performance review is just a coffee ring. Refill?"


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, "entry must be 1-160 chars"
    assert "\n" not in ENTRY, "entry must be one line"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(TITLE)
    print(ENTRY)


if __name__ == "__main__":
    main()
