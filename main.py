"""One Bowl, Five Minutes: Best High-Protein Snack — make.fun entry.

Writes one plain-text recipe line (under 180 characters) to
/output/entry.txt using only the Python standard library.
"""

import os

# One bowl, no cooking: the recipe below is the whole entry.
# Greek yogurt and peanut butter carry the protein, oats give it
# body, and the toppings keep every spoonful interesting.
# The text stays under the contest's 180-character limit.

RECIPE = (
    "Stir 250g Greek yogurt, 2 tbsp peanut butter, 3 tbsp oats and "
    "honey; top with banana slices, crushed peanuts and cinnamon. "
    "Thick, creamy, crunchy \u2014 ~32g protein in 3 minutes."
)


def main() -> None:
    assert 1 <= len(RECIPE) <= 180
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


# Write the one-line recipe to /output/entry.txt.
if __name__ == "__main__":
    main()
