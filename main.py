#!/usr/bin/env python3
"""Write Santa's excuse for the wrong gift to /output/entry.txt."""

import os

ENTRY = (
    "Ho ho, sorry, Maya! I swapped 14 Pine Street with 41 Pine Street, "
    "so you got Mr. Alvarez's extra-strength denture cream and prune coupon — "
    "he's now happily braiding your Barbie's hair."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
