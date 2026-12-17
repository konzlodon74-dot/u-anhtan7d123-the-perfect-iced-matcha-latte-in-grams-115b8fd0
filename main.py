"""Write a short iced matcha latte recipe, measured in grams."""

import os
from pathlib import Path

ENTRY = """ICED MATCHA LATTE (grams)
4g ceremonial matcha
60g water, 75-80C
12g honey or sugar
150g cold milk
Ice
1. Sift matcha into a bowl, add water.
2. Whisk in a W motion 20s until frothy, no clumps.
3. Stir in sweetener while warm.
4. Fill a glass with ice, pour in milk, then matcha slowly on top.
Tip: never use boiling water; above 80C matcha turns bitter. A 1:15 matcha-to-water ratio keeps it vivid, not grassy.
"""


def main():
    out = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
