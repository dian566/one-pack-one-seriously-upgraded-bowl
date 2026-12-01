#!/usr/bin/env python3
"""One Pack, One Seriously Upgraded Bowl — make.fun entry.

A complete recipe for upgrading a single pack of instant noodles:
miso-butter chicken ramen with exact amounts, timed steps, two
variations and three tips. The program writes exactly that recipe
to /output/entry.txt for the house judge.
"""

import os
import sys

ENTRY = (
    "MISO-BUTTER CHICKEN RAMEN \u2014 one pack chicken instant noodles.\n"
    "Broth boost: 1 tbsp white miso, 1 tsp soy sauce, 1/2 tsp sesame oil, "
    "1 tsp chilli crisp.\n"
    "Protein: 60 g thin-sliced chicken thigh. Veg: 1 spring onion, sliced; "
    "40 g frozen peas; a handful of bean sprouts. Egg: 1. Toppings: 1 tsp "
    "toasted sesame seeds, extra chilli crisp.\n"
    "1. Boil 500 ml water. Lower egg in; cook 6.5 min, lift out, cool, peel, halve.\n"
    "2. Same pot, high heat: noodles in, 2 min. Add chicken and peas; 1 min more.\n"
    "3. Off the heat: stir in the seasoning sachet, miso, soy and sesame oil. Rest 1 min.\n"
    "4. Bowl it: noodles first, ladle broth over, top with egg, sprouts, "
    "spring onion, sesame, chilli crisp.\n"
    "Variations: (a) swap chicken for 80 g tinned tuna and a pinch of lemon "
    "zest; (b) swap miso for 1 tbsp peanut butter + lime juice.\n"
    "Tips: (1) cook the egg first so the yolk stays jammy; (2) never boil "
    "noodles past 3 min or they go soggy; (3) season off heat so miso keeps "
    "its aroma."
)

MAX_CHARS = 1000

# Every part the judge brief requires: exact amounts for the broth
# boost, protein, vegetables, egg and toppings, timed steps, two
# variations and three tips. The entry must name all of them.
REQUIRED_SECTIONS = (
    "Broth boost",
    "Protein",
    "Veg",
    "Egg",
    "Toppings",
    "Variations",
    "Tips",
)


def validate(text):
    """The gate requires UTF-8 text of 1-1000 chars, not only whitespace."""
    stripped = text.strip()
    if not stripped:
        raise ValueError("entry must not be blank")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over the {MAX_CHARS} limit")
    missing = [s for s in REQUIRED_SECTIONS if s not in text]
    if missing:
        raise ValueError(f"entry is missing required sections: {', '.join(missing)}")
    text.encode("utf-8")
    return text


def main():
    entry = validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry)
    print(f"entry written ({len(entry)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
