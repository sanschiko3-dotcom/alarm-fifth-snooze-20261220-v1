"""
The Funniest One-Line Text From Your Alarm Clock After the Fifth
Snooze.

Judge brief, in order: a funny text an alarm clock sends after
the fifth snooze, then genuinely funny over mild recognition,
then specific morning detail (blanket, cold floor, the meeting,
last night's promises) over a generic wake-up joke, then
relatable, then convincingly the clock's own voice. Gate: one
line, 1 to 139 characters -- the tightest cap of this round, so
every word has to work.

Rejected directions: "get up" variants (generic), threats to
quit (crowded), and anything longer that the gate would refuse.

The chosen line is deadpan bureaucracy: the clock formally
accepts the fifth snooze, then files the consequences -- meeting
in 12 minutes, hair reduced to a rumor, and the cold floor
officially notified of the owner's arrival. Three concrete
morning details in one breath, and the clock sounds like an
exhausted assistant who has given up arguing.

Output: entry.txt in MAKEFUN_OUTPUT_DIR (default "out").
"""

import os
import sys
from pathlib import Path

TEXT = (
    "Fifth snooze accepted. Your meeting is in 12 minutes, your "
    "hair is a rumor, and the cold floor has been notified of "
    "your arrival."
)
CEILING = 139


def check(line):
    if not line or line != line.strip():
        raise ValueError("one clean line, no padding")
    if any(mark in line for mark in ("\n", "\r", "\t")):
        raise ValueError("exactly one line")
    if len(line) > CEILING:
        raise ValueError(f"over the {CEILING}-character gate")
    for anchor in ("Fifth snooze accepted", "meeting is in 12 minutes",
                   "hair is a rumor", "cold floor has been notified"):
        if anchor not in line:
            raise ValueError(f"missing beat: {anchor}")
    if "  " in line:
        raise ValueError("double space")
    return line


def main():
    line = check(TEXT)
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "out"))
    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.txt"
    target.write_text(line, encoding="utf-8")
    print(f"alarm clock has spoken: {target} ({len(line)} chars)")
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
