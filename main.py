#!/usr/bin/env python3
"""Warning Label for Humans: One Line, Big Laugh.

Writes a single-line safety warning label for humans to /output/entry.txt.
Standard library only, no network, no randomness: deterministic output.
The label reads like a real appliance warning, except the "appliance" is a person.
"""

import os

LABEL = (
    "WARNING: Runs on snacks, sleep, and compliments. "
    "May shut down without notice if any run out."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    assert 1 <= len(LABEL) <= 160, "label must be 1-160 characters"
    assert "\n" not in LABEL and "\r" not in LABEL, "label must be one line"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LABEL)


if __name__ == "__main__":
    main()
