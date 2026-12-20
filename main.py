"""Deterministic one-line entry: butter on a burn, popcorn for a week."""

import os
import sys

LINE = "Grandma swore butter fixes a burn, so I seasoned my own forearm and smelled like movie popcorn for a week."


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    folder = os.path.dirname(out)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
