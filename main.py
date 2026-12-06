#!/usr/bin/env python3
"""Your Alarm Clock's Resignation Letter, In One Line — make.fun
u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2.

Writes the one-line resignation letter of an alarm clock that has
finally had enough of its owner: 154 characters, at most 199, to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

Stdlib only, no network, no clock, no randomness: running it twice
writes identical bytes. The line is written with no trailing newline,
so the file holds exactly the line and nothing else.
"""

import os
import sys

# Resignation, 154 characters: the clock quits after six years of
# 5 a.m. alarms answered with nine minutes of snooze, and hands its
# bell to the kettle.
LINE = (
    "I hereby resign, effective tomorrow at 6 a.m. \u2014 after six years "
    "of 5 a.m. alarms answered with nine minutes of snooze, I am handing "
    "my bell to the kettle."
)


def main() -> int:
    if not 1 <= len(LINE) <= 199:
        print(f"error: line is {len(LINE)} characters, must be 1-199",
              file=sys.stderr)
        return 1
    if LINE.strip() == "" or "\n" in LINE:
        print("error: line must be a single non-blank line", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.txt")
    with open(dest, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    with open(dest, encoding="utf-8", newline="") as f:
        written = f.read()
    if written != LINE:
        print("error: output does not match the line", file=sys.stderr)
        return 1
    print(f"wrote {dest} ({len(written)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
