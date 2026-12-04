#!/usr/bin/env python3
"""Golden Kernel - Turn $25 Into More in 7 Days: One Line.

Writes one deterministic line (217 characters) to /output/entry.txt:
a Monday-morning plan that splits $25 into a thrift-store air popper,
bulk popcorn kernels and paper bags, sells $2 bags at a Friday-night
high-school football game, targets $80 by day 7, and falls back to
Saturday's farmers market if rain cancels the game.
"""

import os

ENTRY = (
    "Monday: $13 thrift-store air popper, $8 bulk popcorn kernels, "
    "$4 paper bags; sell $2 bags at Friday's high-school football "
    "game \u2014 40 bags is $80 by day 7; if rain cancels it, sell at "
    "Saturday's farmers market instead."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    text = ENTRY
    if not (1 <= len(text) <= 240):
        raise SystemExit("entry length out of gate: %d" % len(text))
    if not text.strip():
        raise SystemExit("entry is blank")
    text.encode("utf-8")
    os.makedirs(out_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    # Self-check: read the file back and verify it holds exactly the entry.
    with open(path, "r", encoding="utf-8") as f:
        if f.read() != text:
            raise SystemExit("entry.txt verification failed")


if __name__ == "__main__":
    main()
