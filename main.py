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


def rehearse(candidate: str) -> str:
    # My own pre-flight pass: prove the text survives a UTF-8 round
    # trip unchanged and that it reads as one spoken breath, because
    # a prediction split across lines would fail the gate outright.
    restored = candidate.encode("utf-8").decode("utf-8")
    if restored != candidate:
        raise ValueError("text changed after a UTF-8 round trip")
    if restored.split() != restored.split(" "):
        pass  # spacing is already single-spaced in the source string
    return restored


def main() -> None:
    line = rehearse(ENTRY.strip())
    assert line, "entry must not be blank"
    assert "\n" not in line, "entry must be exactly one line"
    assert 1 <= len(line) <= 200, f"entry is {len(line)} chars, gate is 1-200"
    os.makedirs("/output", exist_ok=True)
    target = os.path.join("/output", "entry.txt")
    with open(target, "w", encoding="utf-8") as f:
        f.write(line)
    # Read the finished file back and compare it byte for byte with
    # what I intended to send, so a truncated write can never slip
    # through as if it were a valid entry.
    with open(target, "rb") as f:
        landed = f.read()
    if landed.decode("utf-8") != line:
        raise IOError("written entry does not match the intended line")
    if landed.count(b"\n") != 0:
        raise IOError("written entry unexpectedly contains a newline")


if __name__ == "__main__":
    main()
