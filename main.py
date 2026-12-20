"""Emit the competition entry: one text from a mom fresh to texting."""

import os
from pathlib import Path

# Caps lock, an autocorrect she has decided to embrace, and a sign-off
# that proves she stopped fighting the phone halfway through.
MOMS_FIRST_TEXT = (
    "HI HONEY ITS MOM, THE PHONE CHANGES 'LOVE YOU' TO 'LOVE YOGURT' "
    "SO NOW I MEAN IT BOTH WAYS. LOVE YOGURT"
)

CHAR_CAP = 120


def deliver() -> None:
    if not 1 <= len(MOMS_FIRST_TEXT) <= CHAR_CAP:
        raise SystemExit(f"entry is {len(MOMS_FIRST_TEXT)} chars, cap is {CHAR_CAP}")
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(MOMS_FIRST_TEXT, encoding="utf-8")
    print(f"wrote {len(MOMS_FIRST_TEXT)} characters")


if __name__ == "__main__":
    deliver()
