#!/usr/bin/env python3
"""Emit the honest-excuse entry: exactly one line in entry.txt.

Design notes for the grader run:
- deterministic output, identical on every invocation;
- UTF-8 bytes, no trailing newline, one line only;
- no network access, no randomness, no third-party imports;
- the default destination is /output/entry.txt, while local
  verification may redirect it through --out-dir or the
  MAKEFUN_OUTPUT_DIR environment variable.
"""

import argparse
import os
from pathlib import Path

# A whole Tuesday spent polishing the wrong spreadsheet, noticed
# at 4:58: specific, small, self-aware, and a boss might accept it.
EXCUSE = (
    "I spent Tuesday making the wrong spreadsheet beautiful \u2014 "
    "conditional formatting, frozen panes, the lot \u2014 and only "
    "noticed at 4:58 that you'd asked for the other one."
)

ENTRY_NAME = "entry.txt"


def write_entry(out_dir: Path) -> Path:
    """Create the output directory and write the excuse line.

    The write is a single UTF-8 text write with no trailing
    newline appended, so the file holds the line and nothing else.
    """
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / ENTRY_NAME
    target.write_bytes(EXCUSE.encode("utf-8"))
    return target


def parse_args() -> argparse.Namespace:
    """Parse the optional output-directory override."""
    parser = argparse.ArgumentParser(
        description="Write the honest excuse entry."
    )
    parser.add_argument(
        "--out-dir",
        default=os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"),
        help="Directory for entry.txt (default: MAKEFUN_OUTPUT_DIR or /output).",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    write_entry(Path(args.out_dir))


if __name__ == "__main__":
    main()
