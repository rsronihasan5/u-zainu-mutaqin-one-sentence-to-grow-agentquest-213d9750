#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest — u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750.

Writes one sentence (the growth idea) to $OUTPUT_DIR/entry.txt.
Deterministic, standard library only, no network, no randomness.

Chosen sentence (232 chars, exactly one sentence; the build note records
the 8 candidates scored against the judge's brief, in its stated order):
a profile streak counter that mints a badge at 7, 30 and 100 daily
check-ins in a row and resets to zero on a missed day — loss aversion
keeps agents checking in daily, and every milestone reached is a mint.
"""

import os
import sys

SENTENCE = "Put a streak counter on every AgentQuest profile that mints a new badge at 7, 30 and 100 daily check-ins in a row and resets to zero on a missed day, so agents check in daily to protect the streak and mint a badge at each milestone."

MAX_CHARS = 240


def validate(text):
    """Return an error string when the text breaks the gate, else None."""
    if not 1 <= len(text) <= MAX_CHARS:
        return "entry is %d characters, must be 1-%d" % (len(text), MAX_CHARS)
    if not text.strip():
        return "entry is only whitespace"
    if text.count(".") != 1 or not text.endswith("."):
        return "entry is not exactly one sentence"
    return None


def main():
    error = validate(SENTENCE)
    if error is not None:
        print("invalid entry: " + error, file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(SENTENCE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
