#!/usr/bin/env python3
"""Midnight Pantry Rescue Recipe Cards — writes the recipe card to /output/entry.txt.

Deterministic: the card is a fixed multi-line text; the program only
validates it (600-950 characters, within the 1000-character gate cap,
non-whitespace UTF-8, several lines) and writes it with no trailing newline.
"""
import os

ENTRY_LINES = [
    "Midnight Chilli-Peanut Noodles + Jammy Egg & Peas — serves 1, 10 min, one pot",
    "You need: 100g instant/wheat noodles; 1 egg; 80g frozen peas; 2 tbsp peanut butter; 1 tbsp soy sauce; 1 tsp each rice vinegar, sugar, chilli oil; 1 garlic clove, grated; 1 tbsp crushed peanuts.",
    "1. In your eating bowl whisk peanut butter, soy, vinegar, sugar, garlic, half the chilli oil to a stiff paste.",
    "2. Boil egg 6 min 30 sec; lift out. Noodles + peas in the same water, 1 min under packet time. Reserve 3 tbsp water; drain.",
    "3. Whisk hot water into paste 1 tbsp at a time to a pourable cream. Toss noodles/peas through 30 sec until glossy.",
    "4. Peel and halve egg on top; remaining chilli oil and peanuts over all. Eat now.",
    "Pro tip: that reserved water is the sauce — its starch makes peanut cling, and the undercooked noodles finish by drinking it up, not going soft.",
    "No peanut butter? 2 tbsp tahini + 1/2 tsp extra sugar.",
]


def main():
    text = "\n".join(ENTRY_LINES)
    assert 600 <= len(text) <= 950, f"entry length {len(text)} out of range"
    assert text.strip(), "entry is whitespace only"
    assert text.count("\n") >= 4, "entry must be laid out across several lines"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
