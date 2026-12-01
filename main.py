"""Write one unpopular food-opinion sentence to $MAKEFUN_OUTPUT_DIR/entry.txt.

Standard library only. Deterministic: the output bytes are fixed.
"""

import os
import sys

LINE = (
    "Cranberry sauce from a can isn't a side dish, it's a dare, "
    "and every year somebody at this table loses."
)


def main() -> int:
    # Gate: the entry must be one plain-text sentence of 1-180 characters.
    text = LINE.strip()
    if not (1 <= len(text) <= 180) or "\n" in text:
        raise SystemExit("entry line must be a single line of 1-180 characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output/entry.txt")
    # MAKEFUN_OUTPUT_DIR is a directory; fall back to /output if a file path was given.
    if out_dir.endswith("entry.txt"):
        path = out_dir
    else:
        path = os.path.join(out_dir, "entry.txt")
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
