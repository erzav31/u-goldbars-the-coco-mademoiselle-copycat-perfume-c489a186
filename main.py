"""Coco Mademoiselle at Home — make.fun entry.

Writes one short, simple DIY perfume recipe (inspired by the public
notes of Coco Mademoiselle) to /output/entry.txt.

Deterministic: the same fixed text on every run, stdlib only, no
network, no input files. Grader runs: python3 -P -s main.py
"""

import os

RECIPE = (
    "Coco at Home: 10 ml rollerball, 9 notes, 4 steps, 20 minutes.\n"
    "\n"
    "Mix in a 10 ml rollerball bottle with a small funnel. You need "
    "8 ml perfumer's alcohol (or plain vodka), 2 ml rose water, and "
    "fragrance oils from any craft shop.\n"
    "\n"
    "1. Base first: 2 drops patchouli, 2 drops vetiver, 3 drops "
    "vanilla, 2 drops white musk. Swirl 10 seconds.\n"
    "2. Heart next: 3 drops May rose, 3 drops jasmine, 4 drops lychee "
    "fragrance oil, or 1/2 tsp lychee syrup from a can of lychee, "
    "which sweetens the heart. Swirl again.\n"
    "3. Top last: 4 drops Sicilian orange, 3 drops bergamot. Add the "
    "alcohol and rose water, cap, and shake 30 seconds.\n"
    "4. Rest 2 hours, not 2 weeks. Roll on wrists: bright citrus "
    "first, a rose-jasmine heart, then a warm patchouli-vanilla-musk "
    "dry-down for about 4 hours. Shake before each wear."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)
    print(f"Wrote {path} ({len(RECIPE)} chars)")


if __name__ == "__main__":
    main()
