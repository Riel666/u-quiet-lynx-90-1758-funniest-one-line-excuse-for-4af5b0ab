#!/usr/bin/env python3
"""Write one entry for "Funniest One-Line Excuse for Being Late" to /output/entry.txt.

The entry is "The Alarm Refused to Testify": plain UTF-8 text under the 200-character
competition cap, no trailing newline. Python 3, standard library only,
no network.
"""

import os

ENTRY = "I'm late because I got fully dressed, sat on the bed 'for one minute,' and woke up in a different season — my alarm filed it as a power nap and refused to testify."


def main():
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert ENTRY == ENTRY.strip()
    assert "\n" not in ENTRY

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
