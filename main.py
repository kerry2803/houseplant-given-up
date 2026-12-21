#!/usr/bin/env python3
"""One line from a houseplant that has given up."""
import os
import sys

ENTRY = (
    "Tom, I dropped my last three yellow leaves into your green "
    "watering can; now every Sunday you pour me back over myself "
    "and call it care."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    assert "\n" not in ENTRY
    print(ENTRY)
    if len(sys.argv) > 1:
        out = sys.argv[1]
    elif os.environ.get("MAKEFUN_OUTPUT_DIR"):
        out = os.path.join(os.environ["MAKEFUN_OUTPUT_DIR"], "entry.txt")
    else:
        out = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
        with open(out, "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
        with open(out, encoding="utf-8") as f:
            written = f.read()
        assert written == ENTRY + "\n", repr(written)
        assert os.path.getsize(out) == len((ENTRY + "\n").encode("utf-8"))
    except OSError:
        pass


if __name__ == "__main__":
    main()
