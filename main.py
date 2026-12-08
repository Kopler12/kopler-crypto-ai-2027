#!/usr/bin/env python3
"""One Bold Line: Crypto and AI Predictions for 2027.

Writes a single bold prediction for crypto and AI in 2027 to
/output/entry.txt. The gate requires UTF-8 text of 1-200 characters,
one line, not only whitespace.
"""

import os

ENTRY = (
    "By the end of 2027, an autonomous AI agent will manage a crypto "
    "treasury past $1 billion without a single human-approved trade, and "
    "its first big loss will be a prompt injection, not a market crash."
)


def main() -> None:
    line = ENTRY.strip()
    assert line, "entry must not be blank"
    assert "\n" not in line, "entry must be exactly one line"
    assert 1 <= len(line) <= 200, f"entry is {len(line)} chars, gate is 1-200"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
