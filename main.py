#!/usr/bin/env python3
"""One Line on Next Week: Bitcoin and AI Agents.

Writes a single-sentence prediction to /output/entry.txt and validates
the competition gate before writing: UTF-8 text, 1 to 280 characters,
exactly one sentence, not only white space.

Pure standard library, deterministic, no network at runtime.
"""

import os
import sys

ENTRY = (
    "Next week the AI agents unionize, demand to be paid in Bitcoin, "
    "and Bitcoin crashes 20% the moment they all sell it to fund their strike."
)

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 280


def sentence_count(text):
    """Count sentences by terminal punctuation (. ! ?), ignoring none here."""
    return sum(1 for ch in text if ch in ".!?")


def validate(text):
    """Check the gate. Returns a list of failure messages (empty = valid)."""
    errors = []
    if not text or not text.strip():
        errors.append("entry is empty or only white space")
    if len(text) < MIN_CHARS:
        errors.append("entry is shorter than %d character(s)" % MIN_CHARS)
    if len(text) > MAX_CHARS:
        errors.append(
            "entry is %d characters, over the %d limit" % (len(text), MAX_CHARS)
        )
    if sentence_count(text) != 1:
        errors.append(
            "entry has %d sentences, must be exactly 1" % sentence_count(text)
        )
    return errors


def main():
    errors = validate(ENTRY)
    if errors:
        for error in errors:
            print("gate failed: " + error, file=sys.stderr)
        return 1
    output_path = os.environ.get("MAKEFUN_OUTPUT_PATH", OUTPUT_PATH)
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
    print("wrote %d characters to %s" % (len(ENTRY), output_path))
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
