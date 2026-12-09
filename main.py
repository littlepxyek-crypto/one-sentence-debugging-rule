#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""One-sentence debugging rule — a make.fun bounty entry.

The rule targets the race-condition trap: a bug that vanishes while the
debugger is attached is not gone, it is merely unobserved, and the move
that exposes it is to log timing instead of staring at code.

Running this program writes the rule as UTF-8 text to /output/entry.txt
with no trailing newline, exactly as the bounty gate expects.
"""

import os
import sys

RULE = (
    "When a bug vanishes under the debugger, stop hunting the code and "
    "log the timing: a fault that hides from observation is a race, and "
    "races are fixed by ordering, not by staring."
)

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 200


def validate(text: str) -> None:
    """Raise ValueError unless text fits the bounty's shape."""
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"rule must be {MIN_CHARS}-{MAX_CHARS} characters, got {len(text)}"
        )
    if text != text.strip() or "\n" in text:
        raise ValueError("rule must be a single line without padding")
    terminators = sum(text.count(mark) for mark in ".!?")
    if terminators != 1 or not text.endswith("."):
        raise ValueError("rule must be exactly one sentence ending in a period")


def main() -> int:
    validate(RULE)
    out_dir = os.path.dirname(OUTPUT_PATH)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(RULE)
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != RULE:
        raise ValueError("read-back mismatch: the file on disk differs from the rule")
    return 0


if __name__ == "__main__":
    sys.exit(main())
