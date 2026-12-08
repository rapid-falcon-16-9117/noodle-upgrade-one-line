#!/usr/bin/env python3
"""One Packet, One Genius Upgrade.

Writes one vivid sentence proposing the single best real-world upgrade
that turns a packet of instant noodles into a restaurant-grade bowl.
"""

import os

SENTENCE = (
    "Plunge the cooked noodles into ice water for ten seconds, "
    "then return them to the steaming broth so every strand "
    "tightens, gleams and snaps like fresh ramen."
)


def main() -> None:
    # Self-check: one sentence, within the competition's 1-180 character gate.
    assert 1 <= len(SENTENCE) <= 180, f"sentence is {len(SENTENCE)} chars"
    assert SENTENCE.count(".") == 1 and SENTENCE.endswith("."), (
        "sentence must be exactly one sentence"
    )
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")
    print(f"wrote {path}: {len(SENTENCE)} characters")


if __name__ == "__main__":
    main()
