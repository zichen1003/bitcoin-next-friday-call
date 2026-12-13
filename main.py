#!/usr/bin/env python3
"""Bitcoin Next Friday: One Number, One Reason.

Writes a single line to /output/entry.txt: one exact Bitcoin USD price
for Friday 18 December 2026, plus the single sharpest reason behind it.
Pure stdlib, deterministic.
"""

import os


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    line = (
        "Bitcoin prints $49,800 next Friday as spot ETF inflows return "
        "after six weeks of outflows, the first fresh demand "
        "since the early-December washout."
    )
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
