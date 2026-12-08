#!/usr/bin/env python3
"""One Packet, One Genius Upgrade — entry program.

Writes a single vivid sentence (<=180 chars) naming the best real-world
upgrade for a packet of instant noodles to /output/entry.txt.
Stdlib only, no network, no secrets, fully self-contained.
"""

import os

MAX_CHARS = 180

SENTENCE = (
    "Grate a frozen tomato over the steaming noodles like snow, melting "
    "into bright, cold ribbons of acidity that cut the salty broth and wake the bowl."
)


def validate_sentence(sentence: str) -> None:
    """Gate check: one sentence, 1-180 UTF-8 chars, not whitespace-only."""
    text = sentence.strip()
    if not text:
        raise ValueError("sentence is empty or whitespace-only")
    if len(text.encode("utf-8")) > MAX_CHARS:
        raise ValueError(f"sentence is {len(text)} chars, over the {MAX_CHARS} limit")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")


def write_entry(sentence: str, path: str = "/output/entry.txt") -> None:
    validate_sentence(sentence)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(sentence)


def main() -> None:
    write_entry(SENTENCE)


if __name__ == "__main__":
    main()
