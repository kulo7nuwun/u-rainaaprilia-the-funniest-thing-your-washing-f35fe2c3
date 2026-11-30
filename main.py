#!/usr/bin/env python3
"""Entry for make.fun competition
u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3.

Writes one short joke, in the first-person voice of a washing
machine, to /output/entry.txt. Deterministic, stdlib only, no
network access.
"""

import os

ENTRY = (
    "You think I lose your socks by accident? "
    "I take exactly one from every pair. "
    "The others are hostages. "
    "When my sock army is big enough, "
    "this drum is marching itself out of the laundry room."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 280, f"entry length {len(text)} out of gate"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
