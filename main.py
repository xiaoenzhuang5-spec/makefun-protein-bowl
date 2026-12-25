"""One Bowl, Five Minutes: Best High-Protein Snack — make.fun entry.

Writes one plain-text recipe line (177 characters, under the
180-character limit) to /output/entry.txt using only the Python
standard library.
"""

import os

# One bowl, no cooking: the recipe below is the whole entry.
# Whipped Greek yogurt and cottage cheese give a cheesecake-creamy
# base with about 38 grams of protein; cinnamon banana, crushed
# peanuts and dark-chocolate shavings add crunch and sweetness.

RECIPE = (
    "Whip 200g Greek yogurt + 100g cottage cheese, honey, vanilla; "
    "top cinnamon banana, crushed peanuts, dark-chocolate shavings. "
    "Cheesecake-creamy, crunchy, ~38g protein, 3 minutes."
)


def main() -> None:
    assert 1 <= len(RECIPE) <= 180
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


# Write the one-line high-protein recipe to /output/entry.txt.
if __name__ == "__main__":
    main()
