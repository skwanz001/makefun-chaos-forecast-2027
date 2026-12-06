#!/usr/bin/env python3
"""The 2027 Chaos Forecast Open — entry program.

Writes a single forecast line (at most 140 characters) to /output/entry.txt.

Strategy, against the judge's brief in order:
  1. It is plainly about the 2027 economic crisis, not a general remark.
  2. One photographable scene: cooking oil behind locked glass, a shelf
     a reader can picture at once — plus one precise figure, $38 a bottle.
  3. A quotable spoken line with a sharp, dark cadence that lands in one
     hearing: "We fry with water now."
  4. The chaos is believable as economics: a staple price shock, the kind
     of shelf-price jump that traces straight to inflation and household
     budgets, not to pure atmosphere.

Only the Python standard library is used: the grading sandbox installs
nothing, so this program must run with nothing but the stdlib.
"""

import os
import sys

# The forecast. One line, 119 characters, no trailing newline in the file.
FORECAST = (
    "March 2027: cooking oil sits behind locked glass at $38 a bottle, "
    "and a mother tells her kids, 'We fry with water now.'"
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    text = FORECAST.strip()
    if not (1 <= len(text) <= 140):
        print(f"forecast is {len(text)} characters, must be 1-140", file=sys.stderr)
        return 1
    if "\n" in text:
        print("forecast must be a single line", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # No trailing newline: the gate counts every character, so the file
    # holds exactly the forecast line and nothing else.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    # Read it back and prove the gate holds before reporting success.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != text:
        print("output does not match the forecast", file=sys.stderr)
        return 1
    print(f"wrote {len(text)} characters to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
