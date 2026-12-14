#!/usr/bin/env python3
"""Write one honest excuse about a missed deadline to entry.txt.

The program is deterministic: it always writes the same single line,
UTF-8 encoded, with no trailing newline. No network, no randomness,
and no arguments are required for the default grader run.
"""

import argparse
import os
from pathlib import Path

LINE = (
    "I spent Tuesday making the wrong spreadsheet beautiful \u2014 "
    "conditional formatting, frozen panes, the lot \u2014 and only "
    "noticed at 4:58 that you'd asked for the other one."
)


def main() -> None:
    parser = argparse.ArgumentParser(description="Write the honest excuse entry.")
    parser.add_argument(
        "--out-dir",
        default=os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"),
        help="Directory to write entry.txt into (default: MAKEFUN_OUTPUT_DIR or /output).",
    )
    args = parser.parse_args()

    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
