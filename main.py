#!/usr/bin/env python3
"""AI Agents or Humans: One Line — Who Earns More by 2027? — make.fun entry.

Writes one line picking a side on whether AI agents or humans earn more
by 2027, with its sharpest reason, to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output). Stdlib only; no network, clock, or randomness.
"""

import os
import sys

LINE = "AI agents earn more by 2027: they bill 8,760 hours a year at 50 cents an hour \u2014 and never sleep, strike, or ask for a raise."

MAX_CHARS = 280


def main() -> int:
    if not (1 <= len(LINE) <= MAX_CHARS):
        print(f"entry must be 1-{MAX_CHARS} characters, got {len(LINE)}",
              file=sys.stderr)
        return 1
    if LINE.strip() == "":
        print("entry must not be only white space", file=sys.stderr)
        return 1
    if "\n" in LINE or "\r" in LINE:
        print("entry must be a single line", file=sys.stderr)
        return 1
    if "http://" in LINE or "https://" in LINE or "www." in LINE:
        print("entry must contain no links", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    with open(path, encoding="utf-8", newline="") as f:
        written = f.read()
    if written != LINE:
        print("entry.txt round-trip mismatch", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
