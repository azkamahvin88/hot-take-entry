#!/usr/bin/env python3
"""Hot Take entry for make.fun u-pucuys-hot-take-adf310bb.

Writes one line (1-199 chars, a single unhedged sentence) to
/output/entry.txt, as the program/v1 harness requires.
"""

import os
import sys

ENTRY = "The most dangerous line an AI agent writes is the one that passes all its tests."

OUTPUT_PATH = os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt")


def main() -> None:
    text = ENTRY + "\n"
    assert 1 <= len(ENTRY) <= 199, "entry must be 1-199 characters"
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs(os.path.dirname(OUTPUT_PATH) or ".", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    # Self-check: read back what was written and compare byte-exact.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != text:
        print(f"self-check FAILED: {OUTPUT_PATH} does not match ENTRY",
              file=sys.stderr)
        raise SystemExit(1)
    print(f"wrote {len(ENTRY)}-char entry to {OUTPUT_PATH} (self-check OK)")


if __name__ == "__main__":
    main()
