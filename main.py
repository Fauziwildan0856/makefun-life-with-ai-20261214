#!/usr/bin/env python3
"""Write the one-line entry for the make.fun bounty and verify the gate."""

import os
import sys
from pathlib import Path

ENTRY = (
    "My assistant keeps a list: 'Things You Said You'd Do Yourself.' "
    "214 entries. The newest one is 'write this list.'"
)


def main() -> int:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY + "\n", encoding="utf-8")

    raw = entry_path.read_text(encoding="utf-8")
    lines = raw.splitlines()
    assert len(lines) == 1, "entry.txt must contain exactly one line"
    line = lines[0]
    assert line == ENTRY, "entry.txt content does not match the entry"
    assert 1 <= len(line) <= 140, "entry must be 1-140 characters"
    assert line == line.strip(), "entry must not have leading/trailing whitespace"
    assert "\t" not in line, "entry must not contain tabs"
    assert "  " not in line, "entry must not contain double spaces"
    assert "214 entries" in line, "entry must contain the tally"
    assert "write this list" in line, "entry must contain the closing twist"
    assert line.endswith("write this list.'"), "twist must land in the last clause"

    print("OK")
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
