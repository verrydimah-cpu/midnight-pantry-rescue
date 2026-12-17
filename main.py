#!/usr/bin/env python3
"""Write the Midnight Pantry Rescue recipe card to /output/entry.txt."""

import os

CARD = """Sardine Spaghetti, Crunchy Pangrattato
Serves 1 | 15 min | 1 pot + 1 pan
Ingredients: 90g spaghetti; 1L water + 10g salt; 120g tin sardines in oil; 30g breadcrumbs (1 stale slice, blitzed); 15ml olive oil + 15ml tin oil; 1 sliced garlic clove; 1g chilli flakes; 10g capers or olives; 10ml lemon juice; black pepper.
Method:
1. Cook spaghetti in the salted water 1 min shy of packet time; reserve 60ml pasta water, drain.
2. Meanwhile, both oils in a wide pan, medium heat: fry crumbs 2-3 min till deep gold; tip onto a plate.
3. Same pan, low: garlic + chilli 30 sec, fragrant not brown. Add sardines + capers; fry 2 min, half broken to flakes, rest in chunks.
4. Add spaghetti + pasta water; toss 1 min till glossy. Off heat: lemon + plenty of pepper. Taste before salting.
Pro tip: Crumbs go on at the table, never in the pan: crisp and oil-soaked, they give parmesan's crunch without the cheese-and-fish clash.
"""


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(CARD)


if __name__ == "__main__":
    main()
