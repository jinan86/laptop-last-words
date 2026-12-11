#!/usr/bin/env python3
"""The Funniest One-Line Thing Your Laptop Said Before Dying.

Writes the entry line to /output/entry.txt. Pure Python 3.13 stdlib,
no network, fully deterministic: two runs produce byte-identical output.
"""

import os

OUTPUT_PATH = "/output/entry.txt"


def build_line() -> str:
    """Return the entry: a dying laptop's last words to its tabs."""
    return "Tell my tabs I loved them. All 47. Even the frozen one."


def validate_line(line: str) -> None:
    """Check the entry line meets the competition gate.

    Must be 1-120 characters, a single line, and not only whitespace.
    """
    if not 1 <= len(line) <= 120:
        raise ValueError(f"entry must be 1-120 characters, got {len(line)}")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")


def main() -> None:
    line = build_line()
    validate_line(line)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
