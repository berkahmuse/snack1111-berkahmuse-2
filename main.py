"""Write the 2 AM three-ingredient snack entry to /output/entry.txt."""

import os

ENTRY = """Pan-Toasted Peanut Butter Banana Sandwich
Ingredients (exactly 3): 2 slices bread, peanut butter, 1 ripe banana.
Halve the banana lengthways. In a dry pan on medium heat, cook it cut-side down for 2 minutes until golden, soft and caramel-sweet. Toast the bread in the same pan until crisp. Spread both slices thickly with peanut butter, lay the warm banana on one, close and press gently. Eat hot: crisp toast, melting salty peanut butter, jammy banana. One pan, one knife, five minutes.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
