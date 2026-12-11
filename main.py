#!/usr/bin/env python3
"""The Friday 5 PM Prod Drop.

Copies the one-line Slack message in entry.txt to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output). The line is stored once, beside this file, so the artifact has
a single source of truth; the written bytes are identical on every run: trailing
whitespace stripped, no terminating newline, UTF-8.
"""

import os
import sys

SOURCE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
CAP = 200  # gate: UTF-8 text, 1..200 characters, not only whitespace


def main():
    with open(SOURCE, "r", encoding="utf-8") as fh:
        line = fh.read().strip()

    if not line or len(line) > CAP:
        print("refusing to write %d-character artifact" % len(line), file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line)

    print("wrote %s (%d chars)" % (target, len(line)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
