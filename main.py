"""Midnight pantry rescue noodles for a make.fun bounty.

Peanut-chilli sauce built in the eating bowl, glossy from noodle water.
Revised: ratios up front, pro tip explains the emulsion.
"""
import os

ENTRY = """Midnight Peanut-Chilli Noodles (serves 1, 10 minutes)
Ingredients: 90 g dried noodles; sauce = 1 tbsp peanut butter, 1 tbsp soy sauce, 1 tsp chilli crisp, 1 tsp rice vinegar, 1 tsp sugar, 3 tbsp hot noodle water; 1 spring onion or a handful of frozen peas; sesame seeds if you have them.
Method: 1. Boil the noodles in salted water until just tender; add frozen peas for the last minute. 2. Whisk the sauce in your eating bowl until glossy, loosening with noodle water a spoon at a time. 3. Drain, keeping a mug of the water, then toss noodles through the sauce for 30 seconds until every strand shines. 4. Top with sliced spring onion and sesame; add a splash more noodle water if it tightens.
Pro tip: the starchy noodle water is the sauce - it emulsifies the peanut butter so it coats instead of clumping."""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    assert 1 <= len(ENTRY) <= 1000
    print(f"entry written ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
