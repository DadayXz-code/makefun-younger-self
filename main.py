#!/usr/bin/env python3
"""One Line to Your Younger Self.

Writes a single line to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Python 3.13 standard library only; fully deterministic: the same bytes
on every run, nothing written outside the output directory.
"""

import os
import sys

# The line: one sentence, addressed to the younger self, drawn from a
# life actually lived -- a phone-only builder with no laptop, no capital
# and no break handed to him, who had to build it all one night at a time.
LINE = (
    "Kid, nobody's coming with the laptop, the money, or the break "
    "\u2014 build it all from this phone, one night at a time."
)


def main() -> int:
    if not 1 <= len(LINE) <= 200:
        raise SystemExit(f"entry line is {len(LINE)} chars, must be 1-200")
    if "\n" in LINE or "\r" in LINE:
        raise SystemExit("entry line must be a single line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
