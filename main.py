"""Write the upgraded instant-noodle recipe to /output/entry.txt.

Deterministic, stdlib only, no network. The entry is one complete
recipe for upgrading a single pack of instant noodles: exact amounts
for the broth boost, protein, vegetables, egg and toppings, timed
cooking steps, two variations and three tips. Gate: 1-1000 chars.

v2: clearer broth-boost wording ("1/2 lime, juiced"), crispy garlic
back in the toppings, a concrete anti-soggy tip ("slurp within
5 min"), and tighter variation lines to stay inside the gate.
"""

import os

ENTRY = (
    "MISO-BUTTER CHILLI-LIME NOODLES\n"
    "1 pack chicken instant noodles + seasoning; 400 ml water.\n"
    "\n"
    "BROTH BOOST: 1 tsp white miso, 1 tsp butter, 1 tsp gochujang, "
    "1/2 lime, juiced, 1 tsp sesame oil. Stir in off heat.\n"
    "PROTEIN: 80 g chicken thigh, sliced thin (or 100 g tofu, cubed). "
    "Fry, 1 tsp oil, high heat, 2 min/side.\n"
    "VEG + EGG: 4 mushrooms sliced; handful spinach; 1 spring onion "
    "sliced. 1 egg, 6 1/2 min boil, 2 min ice bath, halved.\n"
    "TOP: chilli oil, crispy garlic.\n"
    "\n"
    "COOK (12 min):\n"
    "1. Boil water; cook egg, set aside.\n"
    "2. Same water, high heat: noodles 2 min, stirring.\n"
    "3. Add mushrooms + seasoning; simmer 1 min.\n"
    "4. Off heat, stir in boost; rest 1 min.\n"
    "5. Bowl: noodles, broth, spinach, protein, egg, toppings.\n"
    "\n"
    "VARIATIONS: (1) Peanut: miso -> 1 tbsp peanut butter, more "
    "lime. (2) Tom yum: gochujang -> 1 tbsp tom yum paste, basil.\n"
    "\n"
    "TIPS: (1) 400 ml water, not 500 — richer broth. (2) Never boil "
    "miso — it kills aroma, splits butter. (3) Eat at once — "
    "noodles drink broth fast; slurp within 5 min."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
