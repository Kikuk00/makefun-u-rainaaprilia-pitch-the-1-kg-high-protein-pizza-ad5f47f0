#!/usr/bin/env python3
"""Pitch the 1 kg High-Protein Pizza — make.fun entry.

Writes one short pitch for the 1 kg high-protein pizza to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

Python 3.13, standard library only. Deterministic: the same fixed
pitch on every run.

Protein math behind the "around 130g" claim (whole 1 kg pizza):
200g Greek yoghurt ~20g, 200g self-raising flour ~20g, 150g chicken
breast ~46g, 120g mozzarella ~26g, 100g cottage cheese ~11g, 60g
turkey pepperoni ~12g — about 135g in total, stated conservatively
as "around 130g", i.e. about 32g per slice across four slices.
"""

import os

PITCH = (
    "One kilo. Around 130 grams of protein. Still pizza.\n"
    "\n"
    "The trick is the base: 200g Greek yoghurt kneaded into 200g "
    "self-raising flour \u2014 no yeast, no waiting, a dough that bakes "
    "golden at 220\u00b0C in a home oven. Top with 100g tomato sauce, "
    "then load it up: 150g sliced chicken breast, 120g mozzarella, "
    "100g cottage cheese and 60g turkey pepperoni, plus red onion "
    "and oregano.\n"
    "\n"
    "It comes out blistered, bubbling, cheese pulling in strings, "
    "crust crisp underneath and pillowy inside. Four slices, about "
    "32g of protein each \u2014 a post-gym dinner that eats like a cheat "
    "meal, not a compromise. Bake it tonight."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(PITCH)


if __name__ == "__main__":
    main()
