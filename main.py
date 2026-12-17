#!/usr/bin/env python3
"""Write a house cat's one-line formal resignation to entry.txt.

Deterministic and offline: standard library only, no input, no network.
The output directory comes from MAKEFUN_OUTPUT_DIR when set, otherwise
/output, and is created if it does not exist yet.
"""

import os
from pathlib import Path

# Drafts considered while writing this entry. Each keeps the formal
# resignation register, but they differ in grievance and sting:
#   1. the empty-bowl / 6 a.m. complaint (relatable, but the most
#      expected angle);
#   2. the closed bathroom door (fresh, though the resignation stakes
#      are softer);
#   3. defecting to the neighbour who opens cans (funny, but leans on
#      a borrowed sports cliché);
#   4. the litter-box move treated as corporate restructuring, ending
#      on the hairball as the exit interview (chosen: the corporate
#      vocabulary stays perfectly straight while every concrete detail
#      is unmistakably a cat's, and the last phrase lands the sting).
CANDIDATES = (
    "I hereby resign, citing irreconcilable differences: you call "
    "6 a.m. 'too early,' yet expect me to starve politely beside a "
    "visibly empty bowl.",
    "Please accept my resignation: I cannot continue supervising every "
    "shower through a closed door you insist on calling 'privacy.'",
    "I resign effective immediately and will take my talents to the "
    "neighbor who opens cans without saying 'you just ate.'",
    "Effective immediately, I resign: management moved my litter box "
    "six inches in a hostile restructuring, so consider the hairball "
    "on your pillow my exit interview.",
)

# The chosen line: exactly 25 words and 161 characters (162 with the
# trailing newline written to entry.txt), inside both caps.
ENTRY_TEXT = CANDIDATES[3]


def main() -> None:
    words = ENTRY_TEXT.split()
    if not 1 <= len(words) <= 25:
        raise ValueError(f"entry must be 1-25 words, got {len(words)}")
    if not 1 <= len(ENTRY_TEXT) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(ENTRY_TEXT)}")
    if "\n" in ENTRY_TEXT or "\r" in ENTRY_TEXT:
        raise ValueError("entry must be a single line")

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY_TEXT + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
