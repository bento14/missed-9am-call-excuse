"""Missed the 9 AM Call? Best One-Line Excuse Wins (make.fun).

Writes the single-line excuse to /output/entry.txt.
Gate: UTF-8 text, 1-120 characters, not only white space.
"""

import os

# 5-pass edit of the gate winner: "on time" -> "punctual" hardens the
# contrast, "just" is the hinge before the reveal, dash pause read aloud.
LINE = (
    "Sorry, I was punctual — just in last week's Zoom link, "
    "nodding at an empty room for 20 minutes."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
