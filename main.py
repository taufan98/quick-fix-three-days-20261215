#!/usr/bin/env python3
"""Write the one-line status entry for the make.fun bounty.

Deterministic and offline: the same line is written on every run.
"""

import os

LINE = (
    "Five-minute fix, day 3 \u2705 Changed 'Submit' to 'Send' as requested. "
    "The app is in Rust now, the database lives in Ohio, and I have strong "
    "opinions about fonts. Shipped!"
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
