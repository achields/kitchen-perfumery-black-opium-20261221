#!/usr/bin/env python3
"""Black Opium inspired-by recipe entry: emits it, then proves it."""

import os
from pathlib import Path

RECIPE = """INSPIRED BY BLACK OPIUM - 30g beginner batch (not the original)
Coffee-vanilla gourmand: pear, pink pepper, white flowers, warm woods.
INGREDIENTS (grams): perfumer's alcohol 24.00; vanillin 1.20; coffee absolute 0.90; benzoin resinoid 0.70; cedarwood oil 0.55; patchouli oil 0.45; jasmine sambac absolute 0.45; orange blossom absolute 0.35; pear ester 0.25; pink pepper oil 0.15; distilled water 1.00. Total 30.00g.
METHOD: 1) Weigh alcohol into a clean glass bottle (0.01g scale). 2) Add vanillin and benzoin; swirl in a warm water bath, never a flame, until dissolved. 3) Add coffee, patchouli, cedar, then jasmine, orange blossom, pear, pink pepper. 4) Add water last, cap, shake one minute.
MACERATION: rest dark and cool 14 days, shaking daily; chill 24 hours, coffee-filter, then cure 7 more days before wearing.
SAFETY: patch-test inner elbow 24 hours first; stop if red or itchy. Keep off broken skin and eyes, away from flames and children; use only at this dilution."""

PUBLIC_NOTES = ("coffee", "vanilla", "jasmine", "orange blossom",
                "pear", "pink pepper", "patchouli", "cedar")


def check_recipe(text):
    """Every public note present, grams/steps/cure/safety covered, capped."""
    assert 600 <= len(text) <= 1000, f"recipe length {len(text)} out of range"
    lowered = text.lower()
    missing = [note for note in PUBLIC_NOTES if note not in lowered]
    assert not missing, f"public notes missing: {missing}"
    for needed in ("grams", "maceration", "patch-test", "cure"):
        assert needed in lowered, f"recipe must cover {needed}"


def emit():
    check_recipe(RECIPE)
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "output")
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(RECIPE, encoding="utf-8")
    assert target.read_text(encoding="utf-8") == RECIPE, "recipe changed"
    print(f"{len(RECIPE)}/1000 chars -> {target}")


if __name__ == "__main__":
    emit()
