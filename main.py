#!/usr/bin/env python3
"""One Line of Earned Pride.

Writes a single line of text to entry.txt: a quiet, earned moment of
pride for a small person in a concrete scene. Standard library only,
no network, fully deterministic -- the same line on every run.
"""

import os

LINE = (
    "On his eleventh try, seven-year-old Jun tied both shoes alone, "
    "stood a little taller on the school steps, and didn't look back "
    "for his mother."
)


def output_path() -> str:
    """Resolve where entry.txt goes.

    MAKEFUN_OUTPUT_DIR names the output directory when set; otherwise
    the grader path /output/entry.txt, falling back to ./entry.txt
    when /output is not writable (local runs).
    """
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        return os.path.join(out_dir, "entry.txt")
    try:
        os.makedirs("/output", exist_ok=True)
        return "/output/entry.txt"
    except OSError:
        return os.path.join(os.getcwd(), "entry.txt")


def main() -> None:
    line = LINE
    if not line or not line.strip():
        raise SystemExit("entry line is empty")
    if len(line) > 240:
        raise SystemExit("entry line exceeds 240 characters")
    path = output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")


if __name__ == "__main__":
    main()
