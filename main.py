#!/usr/bin/env python3
"""Write the unsent text message entry to entry.txt."""

import os
from pathlib import Path

ENTRY = "hey, I made too much soup again and set out your blue bowl before I remembered you're not just running late anymore."


def validate(text: str) -> str:
    """Validate the entry: 1-240 chars, one line, one sentence ending in a
    period, all printable, no double spaces. Returns the text unchanged."""
    if not 1 <= len(text) <= 240:
        raise ValueError(f"entry must be 1-240 characters, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.endswith("."):
        raise ValueError("entry must end with a period")
    # One sentence: no sentence-ending punctuation before the final period.
    if any(mark in text[:-1] for mark in ".!?"):
        raise ValueError("entry must be a single sentence")
    if not text.isprintable():
        raise ValueError("entry must contain only printable characters")
    if "  " in text:
        raise ValueError("entry must not contain double spaces")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    return text


def main() -> None:
    entry = validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(entry + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
