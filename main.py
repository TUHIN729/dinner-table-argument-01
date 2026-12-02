#!/usr/bin/env python3
"""The Dinner Table Argument Line — make.fun bounty
u-hamsyh-the-dinner-table-argument-line-7ea9b9b1.

Writes one single-sentence unpopular food opinion to /output/entry.txt.
Deterministic, self-contained, no network, no secrets.
"""

import os
import shutil

LINE = (
    "Nobody actually likes the turkey at Christmas; "
    "we all just pretend because carving it makes Dad feel important."
)


def main() -> None:
    # Self-check the gate before writing: one line, 1-180 chars, not blank.
    assert "\n" not in LINE and 1 <= len(LINE) <= 180, "entry line breaks the gate"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # Clear only the contents of the output dir, never the dir itself
    # (the grader mounts it root-owned).
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)
    entry_path = os.path.join(out_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
