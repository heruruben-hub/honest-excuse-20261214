#!/usr/bin/env python3
"""The Honest Excuse — a one-line entry for make.fun.

Writes a single honest excuse for missing a deadline to
/output/entry.txt, falling back to ./output/entry.txt when
/output is not writable (for example, during local testing).
"""

import os

LINE = (
    'Honestly, I estimated "two hours" like a weather app predicts '
    "sunshine \u2014 confidently and wrong \u2014 I was the rain delay. "
    "Sorry, it's done now, on the real timeline "
    "instead of my fantasy one."
)


def write_entry(path):
    """Write the one-line entry to ``path``, creating parent dirs."""
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    return path


def main():
    try:
        written = write_entry("/output/entry.txt")
    except OSError:
        written = write_entry(os.path.join(".", "output", "entry.txt"))
    print(f"Wrote {len(LINE)} characters to {written}")
    print(LINE)


if __name__ == "__main__":
    main()
