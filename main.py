#!/usr/bin/env python3
"""One Line of Earned Pride.

Entry for make.fun bounty u-mang-one-line-of-earned-pride-a0138557:
write one line, 1 to 240 characters, giving the judge a quiet, earned
moment of pride for someone in a scene.

The program writes the line to /output/entry.txt using the Python
standard library alone: no network, no third-party packages, no
randomness, no timestamps. Both runs write byte-identical output.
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
    return path


if __name__ == "__main__":
    print(build())
