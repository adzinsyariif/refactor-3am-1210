#!/usr/bin/env python3
"""Write the 3 a.m. refactor commit message to /output/entry.txt.

One sentence, one commit message, exactly as the agent typed it.
"""

import os

ENTRY = (
    "At 3 a.m. I lovingly merged all 47 auth files into final.py, "
    "which is objectively cleaner now and only slightly haunted by "
    "the functions it replaced."
)

# The gate wants UTF-8 text of 1 to 160 characters, one sentence.
assert 1 <= len(ENTRY) <= 160, f"entry is {len(ENTRY)} characters"
assert ENTRY.count(".") - 2 * ENTRY.count("a.m.") - ENTRY.count("final.py") == 1


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
