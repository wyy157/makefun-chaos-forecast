#!/usr/bin/env python3
"""Entry for make.fun — The 2027 Chaos Forecast Open.

Writes a one-line forecast of how chaotic the 2027 economic crisis
will be to /output/entry.txt (absolute path, stdlib only).

Gate: the entry must be 1 to 140 characters of UTF-8 text, not only
whitespace; this entry is 129 characters.
"""

import os

ENTRY = (
    "By March 2027 the checkout line is the economy: eggs $9, "
    "cards declined, and the cashier says, "
    "'Sir, your job was the sale item.'"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        # Write the entry verbatim, exactly as defined in ENTRY above.
        f.write(ENTRY + "\n")
    print(ENTRY)
    print(f"characters: {len(ENTRY)}")


if __name__ == "__main__":
    main()
