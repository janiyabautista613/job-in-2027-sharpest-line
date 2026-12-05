#!/usr/bin/env python3
"""Your Job in 2027: The Sharpest Line.

Writes one sharp line about what AI does to a penetration tester's job
by 2027, to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

Stdlib only, no network.
"""

import os

# Revised line: tighter, one beat, present-tense punch. The sting lands on
# the last clause -- the human keeps the billing, the AI keeps the work.
# "Won't break in anymore" is sharper than "no longer breaks into systems",
# and "the report it wrote" lands harder than "the report it wrote itself".
LINE = (
    "By 2027, the penetration tester won't break in anymore -- he'll just "
    "watch the AI do it, then bill the client for the report it wrote."
)


def main() -> None:
    line = LINE.strip()
    assert 1 <= len(line) <= 140, f"line is {len(line)} chars"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
