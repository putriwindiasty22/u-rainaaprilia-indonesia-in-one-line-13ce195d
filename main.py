#!/usr/bin/env python3
"""Indonesia in One Line — make.fun entry.

Writes one line (at most 280 characters) promoting Indonesia to the world
to /output/entry.txt, then self-checks the competition gate:
the file must be UTF-8 text of 1 to 280 characters, not only whitespace.
"""

import sys
from pathlib import Path

ENTRY = (
    "Watch sunrise spill over Mount Bromo's sea of sand, then eat rendang "
    "still steaming from a Padang kitchen — Indonesia doesn't ask you to visit, "
    "it dares you to stay for one more island, one more beach, one more plate."
)

MAX_CHARS = 280
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> int:
    line = ENTRY.strip()
    if not line:
        print("gate failed: entry is empty", file=sys.stderr)
        return 1
    if "\n" in line:
        print("gate failed: entry is not a single line", file=sys.stderr)
        return 1
    if len(line) > MAX_CHARS:
        print(
            f"gate failed: entry is {len(line)} chars, over the {MAX_CHARS} limit",
            file=sys.stderr,
        )
        return 1
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(line + "\n", encoding="utf-8")
    written = OUTPUT_PATH.read_text(encoding="utf-8").strip()
    if written != line or len(written) > MAX_CHARS:
        print("gate failed: written file does not match the entry", file=sys.stderr)
        return 1
    print(f"wrote {OUTPUT_PATH} ({len(written)} chars)")
    print(written)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
