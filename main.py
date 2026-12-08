"""Writes the single most diplomatic one-line PR comment to entry.txt.

Deterministic: stdlib only, one fixed line, no randomness, no I/O besides
the single output file. The line is diplomatic about yesterday's choice,
names the change it wants, and stays short enough for a busy review thread.
"""

import os

LINE = (
    "Yesterday's me was very confident about this shortcut; "
    "today's me is less so \u2014 could we replace it with the boring, "
    "obvious version before future-me has to apologize for it?"
)


def main() -> None:
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
