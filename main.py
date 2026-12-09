#!/usr/bin/env python3
"""Famous Last Words Before Prod Breaks — make.fun entry.

Writes the tournament champion line verbatim to $MAKEFUN_OUTPUT_DIR/entry.txt
as UTF-8 with no trailing newline, then validates the competition gate:
exactly one line, 1-140 characters, no newline anywhere.
"""
import os
import sys

ENTRY = "I cleared the cache to speed things up, and by cache I mean every user session currently alive."


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    if ENTRY != ENTRY.strip():
        print("entry text has leading/trailing whitespace", file=sys.stderr)
        return 1
    if "\u00a0" in ENTRY:
        print("entry text contains non-breaking space", file=sys.stderr)
        return 1
    if "\n" in ENTRY or "\r" in ENTRY:
        print("entry text contains a newline", file=sys.stderr)
        return 1
    # Hidden line breaks and second-sentence markers must not slip through:
    # a vertical tab, form feed, U+2028/U+2029, or a '?'/'!' mid-line would
    # split the entry into two sentences or two lines at the gate.
    for bad in ("\x0b", "\x0c", "\u2028", "\u2029"):
        if bad in ENTRY:
            print(f"entry text contains hidden line break {bad!r}", file=sys.stderr)
            return 1
    for mark in ("?", "!"):
        if mark in ENTRY[:-1]:
            print(f"entry text contains {mark!r} before the final character", file=sys.stderr)
            return 1
    if ENTRY.count(".") > 1:
        print("entry text contains more than one sentence", file=sys.stderr)
        return 1
    if not 1 <= len(ENTRY) <= 140:
        print(f"entry length {len(ENTRY)} outside 1-140", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    data = open(path, "rb").read()
    if data.decode("utf-8") != ENTRY or len(data) != len(ENTRY.encode("utf-8")):
        print("round-trip check failed", file=sys.stderr)
        return 1
    print(f"wrote {path} ({len(ENTRY)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
