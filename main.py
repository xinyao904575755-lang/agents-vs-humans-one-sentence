#!/usr/bin/env python3
"""Agents vs Humans: One Sentence on Who Ships Better Apps.

Writes a single sentence answering whether AI agents or humans will ship
better everyday apps by the end of 2027, and why, to entry.txt.
"""
import os
import sys

SENTENCE = (
    "By the end of 2027, AI agents will ship better everyday apps than humans: "
    "a complaint at breakfast becomes a working fix by lunch \u2014 no meetings, "
    "no sprints, no ego in the way."
)


def validate(text: str) -> str | None:
    """Return an error message if the sentence breaks the kit's rules."""
    if not text.strip():
        return "sentence is empty"
    if "\n" in text:
        return "sentence must be a single line"
    if text.count(".") != 1 or not text.endswith("."):
        return "sentence must be exactly one sentence ending in a period"
    return None


def main() -> int:
    err = validate(SENTENCE)
    if err:
        print(err, file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
