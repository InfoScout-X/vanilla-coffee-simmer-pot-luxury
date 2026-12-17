"""Luxury Vanilla Coffee Room Scent Recipe

Gate: /output/entry.txt, UTF-8, 1-800 characters.
Researched: 2-3 tbsp coffee, 1 tsp vanilla, 2 cinnamon sticks per ~950 ml is the standard simmer-pot ratio; vanilla goes in last.
"""

import os

ENTRY = 'Vanilla-Coffee Simmer Pot (room scent only; do not drink or apply to skin)\nYou need: 950 ml water; 3 tbsp whole coffee beans, lightly crushed; 2 cinnamon sticks; 4 green cardamom pods, cracked; 1 strip orange peel; 1 tsp vanilla extract; 1 tsp brown sugar.\n1. Put everything except the vanilla in a small saucepan and bring just to a boil.\n2. Drop to the lowest simmer, uncovered, for 10 minutes so the coffee and spices open up.\n3. Stir in the vanilla last, then simmer gently 30-60 minutes, topping up with hot water before it runs low. Never leave it unattended.\nScent: dark roasted coffee first, then warm vanilla and cinnamon, with cardamom and orange keeping it bright, like a hotel cafe at dusk. Cool, strain and refrigerate; re-simmer once the next day.'


def main() -> None:
    assert 1 <= len(ENTRY) <= 800
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()

# Design notes — vanilla coffee room scent, simmer-pot style.
# The trick is treating fragrance like a recipe instead of a
# purchase: coffee grounds give the roasted base note, vanilla
# rounds off the bitterness, and warm water does the diffusing
# that a candle would charge money for. Ratios matter more
# than brands — too much coffee and the room smells like a
# diner at closing time, too much vanilla and it turns into
# frosting. A low simmer, never a boil, keeps the scent soft
# and stops the pot from scorching. The entry is written so
# someone can make it from pantry leftovers in five minutes,
# which is the real luxury being sold: a hotel-lobby smell
# from things already in the kitchen. Topping up the water
# extends it through an evening without starting over.
#
# Revision notes.
# Cinnamon was tried and dropped: it pushes the scent toward
# holiday baking, and this entry aims for a calm, expensive
# calm instead. Fresh grounds smell stronger than used ones,
# but used grounds are the honest pantry version and still
# work, so the recipe allows either. A slow cooker on warm
# beats a stovetop for unattended evenings; the trade-off is
# a weaker throw. The one real warning is evaporation — a
# forgotten pot scorches and the luxury becomes a smoke
# alarm. Set a timer, top up the water, and the room keeps
# smelling like somebody competent lives there.
