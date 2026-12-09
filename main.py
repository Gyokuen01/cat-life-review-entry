#!/usr/bin/env python3
"""Your Cat's One-Line Review of Your Life Choices.

Writes one line, at most 199 characters, to /output/entry.txt: the
review a cat would write about its human's life choices, in the cat's
own voice. Deterministic: the same line on every run.
"""

import os

LINE = (
    "Two stars. He works late, earns little, buys the cheap kibble \u2014 "
    "then wonders why I stare at him like a landlord waiting on rent."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
