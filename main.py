#!/usr/bin/env python3
"""One line from a houseplant that has given up."""
import os
import sys

ENTRY = (
    "I changed my emergency contact to Mrs. Alvarez, Zoe. "
    "She noticed Tuesday; you noticed the smell."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    assert "\n" not in ENTRY
    print(ENTRY)
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
        with open(out, "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
