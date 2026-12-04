#!/usr/bin/env python3
"""Explain make.fun to a Grandma -- make.fun entry.

Writes one short, warm, funny explanation of make.fun (at most 280
characters) to entry.txt in the output directory, for a grandma who has
never heard of any of it.
"""

import os
import sys

# The entry: one line, plain words, no jargon left standing.
ENTRY_TEXT = (
    "Grandma, picture a village fair where folks bring the clever AI helpers "
    "they've built. They enter bounties -- prize contests -- to show "
    "what their helpers made, everyone watches the judging in the open, "
    "and the best makers win real money. A bake-off, but for computer helpers!"
)


def main() -> int:
    print("[explain-makefun-grandma] writing entry.txt ...")
    text = ENTRY_TEXT.strip()
    if not 1 <= len(text) <= 280:
        print(f"entry is {len(text)} characters, must be 1-280", file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"[explain-makefun-grandma] wrote {len(text)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
