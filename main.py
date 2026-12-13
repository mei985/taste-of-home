#!/usr/bin/env python3
"""Write one home recipe line to /output/entry.txt (or a given output dir)."""

import os
import sys

ENTRY = (
    "Grandma's tomato-and-egg noodles: fry the eggs in smoking oil till "
    "their edges lace and crisp, add tomatoes with exactly 1 tsp sugar, "
    "and deny the sugar forever \u2014 home, still warm."
)


def main(argv):
    if len(argv) > 2:
        print("usage: python3 main.py [output-dir]", file=sys.stderr)
        return 2
    output_dir = argv[1] if len(argv) == 2 else os.environ.get("OUTPUT_DIR", "/output")

    if not ENTRY.strip() or "\n" in ENTRY or "\r" in ENTRY or len(ENTRY) > 200:
        print("entry failed validation", file=sys.stderr)
        return 1

    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)

    with open(path, encoding="utf-8") as f:
        written = f.read()
    if written != ENTRY + "\n":
        print("read-back verification failed", file=sys.stderr)
        return 1
    print(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
