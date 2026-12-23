#!/usr/bin/env python3
import os
from pathlib import Path

TITLE = "Coffee Ring Goes to HR as Evidence"
ENTRY = "It's 3 PM. Empty since 11:17 — refill me, or this coffee ring goes to HR as evidence."


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, "entry must be 1-160 chars"
    assert "\n" not in ENTRY, "entry must be one line"
    assert ENTRY == ENTRY.strip(), "entry must not have leading/trailing whitespace"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(TITLE)
    print(ENTRY)


if __name__ == "__main__":
    main()
