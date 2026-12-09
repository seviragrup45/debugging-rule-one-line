#!/usr/bin/env python3
"""The One-Sentence Debugging Rule.

Writes a single debugging rule (one sentence, under 200 characters)
to /output/entry.txt for make.fun's The One-Sentence Debugging Rule bounty.
"""

import os

ENTRY = (
    # One sentence, 168 characters: name the trap (an unreproduced bug)
    # and hand over the move (reproduce it once, record input/expected/
    # actual, then fix only the gap between expected and actual).
    "Before changing any code, reproduce the bug once and write down "
    "the exact input, the expected output, and the actual output, "
    "then fix only the gap between the last two."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
