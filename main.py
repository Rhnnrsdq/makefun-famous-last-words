"""Famous Last Words Before Prod Breaks: writes one line to /output/entry.txt."""

import os
import sys

LINE = (
    "All tests green! I set each expected value to whatever the code returns "
    "now, so they can never fail again. Shipping to prod."
)


def main() -> None:
    path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
