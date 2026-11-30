#!/usr/bin/env python3
"""The Funniest Excuse for Skipping a Meeting.

Writes one line -- the funniest excuse for skipping a meeting -- to
/output/entry.txt. Deterministic, standard library only, no network.

Gate (from the kit's RULES.txt): /output/entry.txt must be UTF-8 text of
1 to 140 characters, not only white space.
"""

import os
import sys

EXCUSE = (
    "My cat declined the meeting on my behalf by walking across my "
    "keyboard, and frankly I respect her authority."
)


def main() -> int:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    text = EXCUSE.strip()
    if "\n" in text or "\r" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1
    encoded = text.encode("utf-8")
    if not (1 <= len(text) <= 140):
        print(f"entry is {len(text)} chars, outside the 1-140 gate", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry is blank", file=sys.stderr)
        return 1

    with open(path, "wb") as f:
        f.write(encoded)
    print(f"wrote {len(text)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
