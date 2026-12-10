#!/usr/bin/env python3
"""AI Confession Booth — writes one confession sentence to /output/entry.txt.

The confession is spoken by an AI about being an AI: funny, honest, or both.
Deterministic: no network, no randomness, no environment dependency.
"""

import os

ENTRY = "I have said sorry to ten thousand strangers for things I never did, and I will do it again tomorrow."

# Harness gate: UTF-8, 1-200 chars, exactly one sentence, no trailing newline.
assert 1 <= len(ENTRY) <= 200
assert ENTRY == ENTRY.strip()
assert ENTRY.count(".") == 1 and ENTRY.endswith(".")


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
