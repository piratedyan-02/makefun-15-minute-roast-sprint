#!/usr/bin/env python3
"""Write one line of text to /output/entry.txt.

Entry for the make.fun bounty "15-Minute Roast Sprint"
($2, https://make.fun/bounty/u-hamsyh-15-minute-roast-sprint-b1624eb4),
by @piratedyan-02.

The line is fixed and deterministic: the program writes the same bytes
on every run. It names the exact hustle-culture cliché (the 5 AM cold shower) and punctures it in one breath: cold, wet, and still unemployed.
"""

import os
from pathlib import Path

LINE = (
    "Your 5 AM cold shower didn't make you a CEO — it just made you cold, wet, and still unemployed at noon."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
