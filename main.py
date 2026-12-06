#!/usr/bin/env python3
"""One-Liner Open: The Funniest AI Agent Joke.

Writes a single joke about AI agents to /output/entry.txt.

Gate (mirrors the competition's sealed scorer): the entry must be
UTF-8 text of 1 to 280 characters, not only white space, and a
single line. This program validates the line before writing it and
re-validates the file it wrote, failing loudly instead of ever
submitting an invalid entry.
"""

import os
import sys

JOKE = (
    "I asked my AI agent to check its work, so it apologized, "
    "cited a paper that doesn't exist, and resubmitted the same "
    "wrong answer with even more confidence."
)

MAX_CHARS = 280
OUT_PATH = "/output/entry.txt"


def validate(line: str) -> str:
    """Return the line if it passes the gate, else raise ValueError."""
    text = line.strip()
    if not text:
        raise ValueError("entry is blank")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) < 1 or len(text) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} characters, must be 1-{MAX_CHARS}"
        )
    # Must survive a UTF-8 round-trip, as the scorer reads it as UTF-8.
    text.encode("utf-8").decode("utf-8")
    return text


def main() -> int:
    try:
        text = validate(JOKE)
    except ValueError as exc:
        print(f"invalid entry: {exc}", file=sys.stderr)
        return 1

    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)

    # Re-read what was written and gate it again: never trust the write.
    with open(OUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    try:
        validate(written)
    except ValueError as exc:
        print(f"written entry failed gate: {exc}", file=sys.stderr)
        return 1
    if written != text:
        print("written entry differs from validated entry", file=sys.stderr)
        return 1

    print(f"wrote {len(text)}-character entry to {OUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
