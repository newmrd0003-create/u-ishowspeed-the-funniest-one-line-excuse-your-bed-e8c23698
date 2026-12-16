#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Bed Gave for Not Letting You Get Up.

Why this line is strong:
- It is unmistakably the bed talking, in first person, deflecting blame
  like every good excuse ("Don't blame me:") instead of narrating from
  outside.
- Three concrete, bed-specific beats escalate in one breath: the alarm
  giving up, the pillow snitching (the pillow's betrayal), and the foot
  hitting the cold floor and retreating under the blanket.
- The twist reframes the whole scene at the end: the bed is not furniture
  anymore, it is border security enforcing an asylum claim. That final
  reframe is the quotable punchline, and it explains *why* you cannot
  get up rather than just saying you are comfy.
- One line, plain English, well under the 280-character gate, no lists,
  no links, nothing addressed to the judge.
"""

import os
from pathlib import Path

ENTRY = (
    "Don't blame me: the alarm gave up, the pillow snitched, and your foot "
    "touched the cold floor and claimed asylum under the blanket. "
    "I'm not your bed anymore, I'm border security."
)

MAX_CHARS = 280


def main() -> Path:
    assert 1 <= len(ENTRY) <= MAX_CHARS, f"entry must be 1-{MAX_CHARS} chars"
    assert "\n" not in ENTRY, "entry must be a single line"
    assert ENTRY.strip(), "entry must not be only whitespace"
    ENTRY.encode("utf-8")  # gate requires UTF-8 text

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY + "\n", encoding="utf-8")
    print(f"wrote {len(ENTRY)} chars to {entry_path}")
    return entry_path


if __name__ == "__main__":
    main()
