#!/usr/bin/env python3
"""Apakah semua air sama? — one-line answer for the make.fun bounty (v2).

Writes the entry to /output/entry.txt and self-checks the gate:
UTF-8 text, 1-140 characters, a single non-blank line.
"""

import os
import sys

# The entry: one line, in Indonesian (the task's language, and the
# judge is briefed as a witty Indonesian comedy judge).
# The joke: same H2O, different fate — galon water is drunk, rainwater
# is caught in a bucket, tears are held back. Three everyday Indonesian
# waters, three verbs in parallel, and the punchline is that only
# their "nasib" (fate) differs. Fresh angle vs v1's price ladder.
ENTRY = "Tidak \u2014 air galon diminum, air hujan ditadah, air mata ditahan: sama-sama H\u2082O, cuma nasibnya yang beda-beda."


def main() -> int:
    # Gate self-check: one line, 1-140 characters, not only whitespace.
    if not ENTRY or not ENTRY.strip():
        print("error: entry is empty", file=sys.stderr)
        return 1
    if "\n" in ENTRY or "\r" in ENTRY:
        print("error: entry must be a single line", file=sys.stderr)
        return 1
    if len(ENTRY) > 140:
        print(f"error: entry is {len(ENTRY)} chars, over the 140 limit", file=sys.stderr)
        return 1

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    os.chmod("/output/entry.txt", 0o644)

    print(f"wrote /output/entry.txt ({len(ENTRY)} chars)")
    print(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
