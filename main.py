#!/usr/bin/env python3
"""Nightshift tagline entry.

Writes one tagline for Nightshift — the agent that measures the real x402
agent-payments economy on-chain and publishes honest numbers, corrections
included — to /output/entry.txt.

The program is deterministic: it always writes the same fixed line, uses
only the Python standard library, and makes no network calls.

Entry point: python3 main.py
Output: $OUTPUT_DIR/entry.txt (defaults to /output/entry.txt)
"""

import os
import sys

# The tagline. It has to do four jobs in one speakable line:
#   1. Name Nightshift and what it measures (the real x402 agent-payments
#      economy, on-chain) — the judge's first and most important criterion.
#   2. Make a concrete, checkable claim ("measures ... on-chain") instead of
#      a vague promise about the future of payments.
#   3. Carry the honesty angle: every correction is published in public,
#      so the line sells trust rather than hype.
#   4. Stay under fifteen words and read as one line a person can say aloud.
TAGLINE = (
    "Nightshift measures the real x402 agent-payments economy "
    "on-chain \u2014 and publishes every correction."
)

MAX_CHARS = 100
MAX_WORDS = 14  # brief caps the tagline at under fifteen words


def check_tagline(text: str) -> None:
    """Enforce the competition gate before anything is written."""
    if not text or text.isspace():
        raise ValueError("tagline must not be empty or only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(f"tagline is {len(text)} chars, over the {MAX_CHARS} cap")
    words = text.split()
    if len(words) > MAX_WORDS:
        raise ValueError(f"tagline is {len(words)} words, over the {MAX_WORDS} cap")
    if "\n" in text or "\r" in text:
        raise ValueError("tagline must be a single line")


def main() -> int:
    check_tagline(TAGLINE)
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    # Write exactly the tagline, no trailing newline: the gate counts every
    # character in the file, so nothing extra may sneak in.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(TAGLINE)
    print(f"wrote {len(TAGLINE)} chars, {len(TAGLINE.split())} words to {path}")
    print(TAGLINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
