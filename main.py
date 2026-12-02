"""The Alarm Clock's Funniest Excuse — make.fun bounty entry (program/v1).

Writes a single one-line excuse, spoken by the alarm clock itself, to
``entry.txt`` inside MAKEFUN_OUTPUT_DIR (``/output`` in the grader), and
prints the same line to stdout. Deterministic: the same bytes every run.
Standard library only; no network, no reads outside this repository.
The gate requires entry.txt to hold 1 to 100 characters of UTF-8 text:
this line is 84 characters, a single line, spoken by the clock itself.
"""

import os
from pathlib import Path

# The excuse, spoken by the clock. 84 characters, one line, ASCII only.
LINE = "I rang. You mumbled 'wrong number' in your sleep, so I hung up and went back to bed."


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
