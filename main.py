"""Shampoo Bottle Has Custody.

The excuse for leaving Priya on read: her 9:41 message was read
in the shower, the perfect reply was composed to the shampoo
bottle, and by 9:43 the bottle had custody of that reply.
"""

import os
from pathlib import Path

LINE = (
    "Sorry, Priya, I read your 9:41 message in the shower, composed "
    "a perfect reply to the shampoo bottle, and by 9:43 he had "
    "custody of it."
)


def main() -> None:
    assert 1 <= len(LINE) <= 240, "the line must fit the 240 character cap"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
