#!/usr/bin/env python3
"""Earned Pride — one quiet line about a mother who taught herself to read.

This is the entry for the make.fun "One Line of Earned Pride" bounty:
a single line, 1 to 240 characters, about pride that was earned slowly
rather than announced. The line follows a mother who learned to read at
sixty-two, one page a night after her shift, and who last week read her
granddaughter to sleep without stopping once.

main.py does one small job: it checks the line fits the length rule and
writes it to entry.txt in the output directory, using only the Python
standard library — no network, no extra packages, no randomness, no
timestamps — so running it twice produces byte-identical output.
"""

import os

LINE = "My mother learned to read at sixty-two, one page a night after her shift — last week she read my daughter to sleep, without stopping once."


def build():
    if not 1 <= len(LINE) <= 240:
        raise ValueError("entry line must be 1-240 characters, got %d" % len(LINE))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # Summary log: the line's length is the one number that matters here.
    print("wrote %s (%d characters)" % (path, len(LINE)))
    return path


if __name__ == "__main__":
    print(build())
