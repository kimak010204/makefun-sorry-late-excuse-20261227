#!/usr/bin/env python3
"""Write one late-reply excuse to the grader's output directory."""

import os

EXCUSE = (
    "Sorry, I replied in my head so convincingly "
    "my thumbs thought their shift was over."
)


def main() -> None:
    assert 1 <= len(EXCUSE) <= 160, "excuse must fit the one-line cap"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE)


if __name__ == "__main__":
    main()
