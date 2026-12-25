"""One-line recipe for the perfect bowl of ramen.

Writes the entry line to /output/entry.txt.
Standard library only, no network.

Two candidates were drafted against the judge brief (complete recipe
naming broth, noodles, tare, toppings and one memorable trick;
cookable as written with concrete timing and seasoning; a specific
surprising trick; one sentence; no vague slogans):

Winner: chicken shoyu built on charred ginger and shiitake, measured
soy-mirin tare, timed noodles, and brown-butter miso whisked in off
the heat as the memorable trick.

Runner-up (not submitted): "Simmer dashi 10 min with ginger and
shiitake, whisk in 2 tbsp miso, soy and sesame oil off heat, boil
fresh noodles 90 sec, top with jammy egg, corn and scallions, then
add yuzu kosho." It loses because the dashi is never really built
and yuzu kosho is just an ingredient added at the end, where the
winner's broth is built in the line and its trick changes the bowl.
"""

import os

# Revision 1: quantify the trick (1 tbsp brown-butter miso) so the
# line stays cookable as written; drop "fresh" to stay under the
# 200-character gate without losing the noodle timing.
# Revision 2 (final): parallel imperative verbs (simmer, add, boil,
# top, then whisk) so the single sentence reads as steps a cook can
# follow tonight, with the brown-butter miso trick landing last.
LINE = (
    "Simmer chicken stock 15 min with charred ginger and shiitake, "
    "add 2 tbsp soy-mirin tare, boil noodles 90 sec, top with "
    "jammy egg, nori and scallions, then whisk 1 tbsp brown-butter "
    "miso in off heat."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
