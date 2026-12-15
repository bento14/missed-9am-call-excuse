"""Missed the 9 AM Call? Best One-Line Excuse Wins (make.fun).

Writes the single-line excuse to /output/entry.txt.
Gate: UTF-8 text, 1-120 characters, not only white space.

v2: v1's wrong-Zoom-link premise fell 265/3044 -> 741/3895, so this
changes family to a domestic mishap that makes joining impossible.
25 candidates, sliced head-to-head gate vs v1, 5-pass edit:
see CANDIDATES.md.
"""

import os

# 5-pass edit, power pass: "talked" -> "negotiated" — a hostage
# negotiation with a toddler is exactly how it feels, and the giggling
# contrast before it is the punch. Read aloud, the comma pause lands it.
LINE = (
    "Sorry — my toddler locked herself in the bathroom at 8:55, "
    "giggling while I negotiated through the keyhole."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
