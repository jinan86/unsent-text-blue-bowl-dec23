#!/usr/bin/env python3
"""Write one unsent text message to entry.txt.

The whole entry is a single sentence in the voice of a real text:
a small domestic habit (too much soup, a particular blue bowl set
out by reflex) carrying the moment the sender remembers the person
is not simply late, but gone. No explanation, no second sentence.
"""

import os
from pathlib import Path

ENTRY = (
    "hey, I made too much soup again and set out your blue bowl "
    "before I remembered you're not just running late anymore."
)


def validate(text: str) -> str:
    """Return text if it passes every gate and craft check, else raise."""
    if not isinstance(text, str):
        raise TypeError("entry must be a string")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing space")
    if not 1 <= len(text) <= 240:
        raise ValueError("entry must be 1-240 characters")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if "  " in text:
        raise ValueError("entry must not contain double spaces")
    if not text.isprintable():
        raise ValueError("entry must be printable text")
    if not text.endswith("."):
        raise ValueError("entry must end with a full stop")
    body = text[:-1]
    if any(mark in body for mark in ".!?"):
        raise ValueError("entry must be exactly one sentence")
    if not text.startswith("hey, "):
        raise ValueError("entry must open like a real text message")
    for detail in ("soup", "blue bowl", "running late"):
        if detail not in text:
            raise ValueError(f"entry must keep the concrete detail: {detail}")
    # The file is written as UTF-8; make sure it encodes cleanly.
    text.encode("utf-8")
    return text


def main() -> None:
    text = validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
