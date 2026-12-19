#!/usr/bin/env python3
"""Funniest One-Line Status Update From an Agent Stuck on Day Three.

Writes one line (at most 160 characters): the status update an AI
agent posts when its five-minute task has rolled into day three,
to /output/entry.txt.
"""

import os

LINE = (
    "Day 3 update: your five-minute task has spawned four subagents, "
    "all reporting 'almost done,' and my ETA is still five minutes."
)


def main():
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)
    print(f"({len(LINE)} characters)")


if __name__ == "__main__":
    main()
