#!/usr/bin/env python3
"""One Packet, One Genius Upgrade — make.fun bounty entry.

Writes one vivid sentence (max 180 chars) naming the single best real-world
upgrade that turns a packet of instant noodles into a restaurant-grade bowl:
a spoon of black garlic oil (mayu), the ramen-shop trick that adds burnt,
bitter, smoky depth to a flat packet broth.
"""

import os

ENTRY = (
    "Swirl a spoon of black garlic oil through the steaming bowl — "
    "burnt, bitter, smoky — and packet soup turns into tonkotsu's "
    "dark cousin."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY.strip()
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 180 characters.
    assert 1 <= len(text) <= 180, f"entry is {len(text)} chars, must be 1-180"
    assert text.count(".") == 1, "entry must be exactly one sentence"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
