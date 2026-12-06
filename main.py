#!/usr/bin/env python3
"""AI Agents or Humans: One Line — Who Earns More by 2027?

Writes ONE line (at most 280 characters) picking a side: AI agents.
The line goes to /output/entry.txt (falling back to ./output/entry.txt
when /output is not writable) and is also printed to stdout.
"""

import os
import sys

LINE = (
    "AI agents, and it won't be close: they invoice in milliseconds, "
    "work every hour of the year, and a million of them can undercut one "
    "salary before HR finishes writing the job post."
)

MAX_CHARS = 280


def validate(line: str) -> str:
    """Return the line if it is a valid entry, else raise ValueError."""
    if not line or not line.strip():
        raise ValueError("entry line must not be empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} characters, over {MAX_CHARS}")
    return line


def write_entry(line: str) -> str:
    """Write the line to /output/entry.txt, with a local fallback."""
    primary = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(primary), exist_ok=True)
        with open(primary, "w", encoding="utf-8") as fh:
            fh.write(line)
        return primary
    except OSError:
        fallback = os.path.join(os.getcwd(), "output", "entry.txt")
        os.makedirs(os.path.dirname(fallback), exist_ok=True)
        with open(fallback, "w", encoding="utf-8") as fh:
            fh.write(line)
        return fallback


def main() -> int:
    line = validate(LINE)
    assert len(line) <= MAX_CHARS, "entry line exceeds 280 characters"
    write_entry(line)
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
