"""Bank account texts its owner at 2 A.M. after an impulse purchase.

Choice: the account speaks like a tired partner, not a bank alert. A specific
absurd purchase (a life-size cardboard cutout of yourself), the exact price,
and the wrecked balance make the damage concrete in one read, and the last
clause lets the account join the owner's denial instead of lecturing — the
account is an accomplice now, which is funnier than a fraud warning.
"""

import os
from pathlib import Path

LINE = (
    "Hi, it's your checking account. You just paid $47.99 for a life-size "
    "cardboard cutout of yourself. Balance: $12.04. We're both pretending "
    "this was a business expense."
)


def main() -> None:
    # Gate check first: fail loudly rather than emit an out-of-spec entry.
    assert 1 <= len(LINE) <= 179, f"line is {len(LINE)} chars, gate is 1-179"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
