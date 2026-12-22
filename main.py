#!/usr/bin/env python3
"""Empty Mug, 3 PM: One Text, 160 Characters — make.fun entry.

Writes one text (130 characters) from an empty desk mug begging its
owner for an afternoon refill to /output/entry.txt.
"""
import os

TEXT = (
    "hey. mug here. it's 3pm, i'm empty, you sipped air twice, "
    "and the water bottle just winked. refill me before i become a flowerpot."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
