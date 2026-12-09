"""Famous Last Words Before Prod Breaks — make.fun one-liner entry.

Writes the entry line to ``entry.txt`` inside ``MAKEFUN_OUTPUT_DIR``.
The line is a single sentence (95 chars, no trailing newline): a
developer "clears the cache" to speed things up — where "cache" turns
out to mean every user session currently alive.
"""

import os
import sys

# The entry line. Frozen — do not edit the wording.
ENTRY = "I cleared the cache to speed things up, and by cache I mean every user session currently alive."


def main():
    """Write ENTRY to entry.txt under MAKEFUN_OUTPUT_DIR."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("error: MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1

    # Gate 1: no line breaks of any kind — the entry must stay one line.
    if "\n" in ENTRY or "\r" in ENTRY:
        print("error: ENTRY contains a newline", file=sys.stderr)
        return 1

    # Gate 2: no hidden line/paragraph separators either.
    for bad in ("\x0b", "\x0c", "\u2028", "\u2029"):
        if bad in ENTRY:
            print(f"error: ENTRY contains hidden break {bad!r}", file=sys.stderr)
            return 1

    # Gate 3: "?" and "!" may only appear as the final character.
    if "?" in ENTRY[:-1] or "!" in ENTRY[:-1]:
        print("error: ENTRY has ? or ! before the last character", file=sys.stderr)
        return 1

    # Gate 4: at most one sentence-ending period.
    if ENTRY.count(".") > 1:
        print("error: ENTRY has more than one period", file=sys.stderr)
        return 1

    # Gate 5: length must fit the one-liner limit (1-140 chars).
    if not 1 <= len(ENTRY) <= 140:
        print(f"error: ENTRY length {len(ENTRY)} is outside 1-140", file=sys.stderr)
        return 1
    # Write ENTRY with no trailing newline.
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

    # Round-trip check: what is on disk must be ENTRY, byte for byte.
    with open(path, "rb") as f:
        raw = f.read()
    if raw.decode("utf-8") != ENTRY or len(raw) != len(ENTRY.encode("utf-8")):
        print("error: round-trip verification failed", file=sys.stderr)
        return 1

    print(f"wrote {path} ({len(ENTRY)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
