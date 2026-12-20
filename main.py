#!/usr/bin/env python3
"""Write the one-line entry for the toddler negotiation bounty.

The judge is briefed as a comedy editor who can hear a real toddler,
so the line is built as an actual toddler trade: a tiny concession
(three peas), a doubled demand (the dinosaur book twice), and a
bedtime deadline no parent can enforce (when the moon gets tired).
"""

import os
from pathlib import Path

LINE = (
    "Deal: I eat three peas, you read the dinosaur book twice, "
    "and bedtime moves to when the moon gets tired."
)


# Construction note: "three peas" is the smallest concession a toddler
# can offer with a straight face, so it opens the trade and makes the
# doubled book and the moon deadline sound like the parent's problem.
def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
