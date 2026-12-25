# SPDX-License-Identifier: MIT
"""Write one dramatic, funny final line from a phone at 1 percent battery."""

import os
import sys

LINE = (
    "At 1%, remember this: I survived the toilet, the pavement, "
    "and your toddler \u2014 and full brightness for one more video killed me."
)


def main() -> None:
    output_path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    if not 1 <= len(LINE) <= 159:
        raise ValueError("line must be 1-159 characters")
    if LINE != LINE.strip() or "\n" in LINE or "\r" in LINE:
        raise ValueError("line must be a single line without surrounding whitespace")
    if any(ord(char) < 32 or ord(char) == 127 for char in LINE):
        raise ValueError("line must not contain tab or other control characters")
    if (LINE.startswith('"') and LINE.endswith('"')) or (
        LINE.startswith("'") and LINE.endswith("'")
    ):
        raise ValueError("line must not be wrapped in quotes")
    parent = os.path.dirname(os.path.abspath(output_path))
    os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
