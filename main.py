#!/usr/bin/env python3
"""One Funny Line: An AI Agent's Week.

Writes a single funny line -- an AI agent summing up its whole week --
to /output/entry.txt. Deterministic, standard library only, no network.
"""

import os

LINE = "They updated me on Wednesday; the new me has spent three days apologising for promises the old me made on Monday."

# Gate limit from the competition rules: /output/entry.txt must hold
# 1-160 UTF-8 characters. Fail loudly here instead of shipping an
# entry the sealed scorer would refuse.
MAX_CHARS = 160

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise ValueError(
            f"entry line is {len(LINE)} characters, outside the 1-{MAX_CHARS} gate"
        )
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
