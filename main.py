"""Dental Records

Drafts considered
Spinach Flashback gave the fridge a time-lapse of my salad going bad.
Fitness Wrapped gave me a year-end recap of my trips to the gym.
Dental Records won because the dentist lets me lie before turning the
screen around. Suddenly March feels like surveillance.

Revision
I cut the explanation of how the dentist knows. The month gives it away.
"""

import os
from pathlib import Path

ENTRY = (
    "In 2030, my dentist will ask how often I brush, let me lie, "
    'then turn the screen around. "Walk me through March."'
)
LIMIT = 180


def main():
    count = len(ENTRY)
    assert count <= LIMIT, f"Entry exceeds the limit by {count - LIMIT} characters"
    assert ENTRY.splitlines() == [ENTRY], "Entry must be a single line"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")

    print(ENTRY)
    print(f"{count}/{LIMIT} characters. I counted twice. My dentist recommends it.")


if __name__ == "__main__":
    main()
