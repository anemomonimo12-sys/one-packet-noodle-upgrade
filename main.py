#!/usr/bin/env python3
"""One Packet, One Genius Upgrade — entry program.

Writes a single vivid sentence (<=180 chars) naming the best real-world
upgrade for a packet of instant noodles to /output/entry.txt.
Stdlib only, no network, no secrets, fully self-contained.
"""

import os

SENTENCE = (
    "Grate a frozen tomato over the steaming noodles like snow, melting "
    "into bright ribbons of acidity that cut the salty broth and wake the bowl."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
