#!/usr/bin/env python3
"""Late Again: Funniest One-Line Excuse.

Writes one line to /output/entry.txt: the funniest excuse for being
late to work. Deterministic: the same line every run.
"""

import os
import sys

ENTRY = (
    "The lift stopped between floors, and the emergency button and I had "
    "a twenty-minute negotiation about who calls for help."
)


def verify() -> None:
    """Smoke-test: the entry must satisfy the sealed gate (1-159 chars)."""
    text = ENTRY
    assert text.strip(), "entry must not be only white space"
    assert 1 <= len(text) <= 159, f"entry is {len(text)} chars, gate is 1-159"
    text.encode("utf-8")
    assert "\n" not in text, "entry must be a single line"
    print(f"verify ok: {len(text)} chars, {len(text.encode('utf-8'))} bytes, "
          "UTF-8, within gate 1-159")


def main() -> None:
    if "--verify" in sys.argv:
        verify()
        return
    out_dir = sys.argv[1] if len(sys.argv) > 1 else "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {path}: {len(ENTRY)} chars")


if __name__ == "__main__":
    main()
