#!/usr/bin/env python3
"""Pitch the 1 kg High-Protein Pizza.

Writes one short pitch to /output/entry.txt. The pitch sells a full
kilo of pizza that still lands about 142 g of protein: a 320 g dough
from 250 g strong bread flour, 120 g tomato sauce, 200 g mozzarella,
180 g chicken breast, 80 g lean ham and 30 g parmesan, finished with
peppers and red onion. The weights add up to one kilogram and the
protein maths is honest supermarket arithmetic, so the pitch can be
concrete about amounts without inventing anything.
"""

import os

OUTPUT_PATH = "/output/entry.txt"

# Final pitch, revised once from the first draft: the revision adds
# the 250 g flour figure so the dough's protein is as concrete as the
# toppings', and gives the chicken its garlic so the eating sells
# itself before the numbers land.
PITCH = (
    "Meet the kilo that lifts back. This 1 kg high-protein pizza stacks "
    "180 g of garlicky chicken breast and 80 g of lean ham over 200 g of "
    "stretchy mozzarella and a 30 g parmesan blizzard \u2014 142 g of protein "
    "riding on 320 g of golden, leopard-spotted dough from 250 g strong "
    "bread flour, under 120 g of bright tomato sauce, with peppers and "
    "red onion for crunch. No protein powder, no rubbery tricks: one "
    "supermarket trip, then stretch, sauce, load, and blast 10 minutes "
    "in your hottest home oven. Eight slices, each pulling its weight "
    "at about 18 g of protein."
)


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(PITCH)


if __name__ == "__main__":
    main()
