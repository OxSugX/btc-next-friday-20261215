#!/usr/bin/env python3
"""Bitcoin Next Friday: One Number, One Reason.

Writes one line to entry.txt in the output directory: a single exact
Bitcoin USD price for Friday, Dec 18, 2026, and the one reason behind it.

Reasoning (checked Tue 15 Dec 2026): BTC traded near $45,300, down about
3.4% in 24h with an intraday low near $43,666, after the Fed's Dec 9 hike
to 4.00-4.25%. US spot Bitcoin ETFs posted three straight sessions of net
outflows (-$289M on Dec 14). With the marginal buyer selling into every
bounce, a retest of the low zone by Friday is the base case: $43,850.

Stdlib only. Output dir from MAKEFUN_OUTPUT_DIR, fallback /output.
Any directory created inside the output dir is chmodded 0755 at once.
"""

import os
import sys

LINE = (
    "Bitcoin closes Friday, Dec 18 at $43,850: spot ETFs have bled three "
    "straight sessions since the Fed's Dec 9 hike, so bounces meet "
    "sellers, not bids."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if not os.path.isdir(out_dir):
        # Local runs only; the grader provides /output. A directory we
        # create is chmodded 0755 at once; never chmod /output itself
        # (EPERM there rejects the run).
        os.makedirs(out_dir, exist_ok=True)
        if os.path.abspath(out_dir) != "/output":
            os.chmod(out_dir, 0o755)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(LINE)
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
