#!/usr/bin/env python3
"""Kitchen Perfumery entry: an original inspired-by home perfume recipe.

Writes one short recipe (grams, mixing, maceration, patch-test note)
to /output/entry.txt. The blend is built only from the public notes
lemon, grapefruit, mint, ginger, cedarwood, sandalwood and incense.
"""

# Concentrate, in grams. Citrus and mint open bright, ginger adds the
# spicy heart, and the woods plus incense carry the dry base.
NOTES = [
    ("grapefruit", 3.0),
    ("lemon", 2.5),
    ("mint", 0.8),
    ("ginger", 1.2),
    ("cedarwood", 3.5),
    ("sandalwood", 2.5),
    ("incense", 1.5),
]
ALCOHOL_G = 85.0  # perfumer's alcohol; 15 g oils + 85 g = 100 g, ~15%

RECIPE = """Inspired-by Bleu de Chanel (original home blend, not the house formula) - 100 g, ~15% perfume.
Weigh on a 0.1 g scale into a glass beaker: grapefruit 3.0 g, lemon 2.5 g, mint 0.8 g, ginger 1.2 g, cedarwood 3.5 g, sandalwood 2.5 g, incense 1.5 g (15.0 g oils total).
Mix base first: cedarwood, sandalwood, incense; stir in ginger, then citrus and mint last so the bright top stays fresh. Add 85.0 g perfumer's alcohol, swirl until clear.
Macerate capped in a cool dark place 2-4 weeks, shaking daily the first week. If cloudy, chill overnight and filter through a coffee filter. Bottle in dark glass; rest 48 hours before wearing.
Safety: patch-test a drop inside the elbow, wait 24 hours, and stop if irritated; keep away from flame and eyes, never spray sunburnt skin.
"""


def main() -> None:
    total_oils = round(sum(weight for _, weight in NOTES), 1)
    assert total_oils == 15.0, total_oils
    assert total_oils + ALCOHOL_G == 100.0
    text = RECIPE.strip() + "\n"
    assert 1 <= len(text) <= 800, len(text)
    assert text.strip()
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)
    print(f"wrote /output/entry.txt ({len(text)} characters)")


if __name__ == "__main__":
    main()
