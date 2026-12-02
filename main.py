#!/usr/bin/env python3
"""One Pound, One Perfect Banana Cake — make.fun entry.

Writes one complete classic banana cake recipe to /output/entry.txt.
Gate: UTF-8 text, 1-1000 characters, not only whitespace.
"""

import os

RECIPE = """ONE-POUND BANANA CAKE
1 lb (454 g) each: plain flour, butter, sugar, eggs (about 9 large), very ripe black-spotted bananas, mashed.
Cream butter and sugar 4 minutes until pale. Beat in eggs one at a time, then fold in bananas and flour in two batches, stirring just until no dry streaks show.
Pour into a greased 23x13 cm loaf pan. Bake at 175°C (350°F) 55–65 minutes, until a toothpick comes out clean. Cool 10 minutes in the pan.
The crumb is soft, moist and golden, the crust smells of caramel, the banana deep and honeyed in every bite.
VARIATIONS: 1) Fold in dark chocolate chips and espresso for a mocha ripple. 2) Scatter brown-butter crumble with toasted pecans on top before baking.
TIPS: 1) Bananas black all over: starch turned to sugar keeps the crumb moist. 2) Room-temperature eggs and butter, and never open the oven in the first 30 minutes, so it rises evenly. 3) Vanilla and a pinch of cinnamon lift the banana flavour instead of hiding it."""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print(f"Wrote /output/entry.txt ({len(RECIPE)} characters)")

if __name__ == "__main__":
    main()
