"""Missed the 9 AM Call? Best One-Line Excuse Wins (make.fun).

Writes the single-line excuse to /output/entry.txt.
Gate: UTF-8 text, 1-120 characters, not only white space.

v3: v2's toddler-keyhole premise fell 2667/4558 -> 2692/4656, so
this changes family to a universal adult lockout that makes joining
impossible. 25 candidates, sliced head-to-head gate vs v2, 5-pass
edit: see CANDIDATES.md.
"""

import os

# 5-pass edit, power pass: "closed" -> "clicked shut" — the small
# sound is the exact moment he knew. Read aloud, the comma before
# "and the parcel" is the beat where the second misfortune lands:
# locked out in a bathrobe, for a parcel that was not even his.
LINE = (
    "Sorry — I stepped out in my bathrobe for a parcel at 8:57, "
    "the door clicked shut, and the parcel was for next door."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
