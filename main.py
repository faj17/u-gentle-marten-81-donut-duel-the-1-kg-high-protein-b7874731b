#!/usr/bin/env python3
"""Donut Duel: The 1 kg High-Protein Recipe.

Writes one complete donut recipe for 1 kg of high-protein flour to
/output/entry.txt (the gate: UTF-8 text, 1-1000 characters).

Baker's percentages (on 1000 g flour): yeast 1.1%, sugar 12%, salt 1.2%,
butter 8%, milk 48% + 2 eggs (~10%) -> total hydration ~58%, the sweet
spot for a tender, well-risen donut from strong flour.
"""

import os

RECIPE = """1 KG HIGH-PROTEIN DONUTS - pillowy, golden, about 24
Dough: 1000 g high-protein flour, 11 g instant yeast, 120 g sugar, 12 g salt, 2 eggs (100 g), 480 ml warm milk (40\u00b0C), 80 g soft butter, 1 tsp vanilla.
1. Mix flour, yeast, sugar, salt. Add milk, eggs, vanilla; knead 10 min until smooth.
2. Add butter; knead 8 min more until stretchy (windowpane). Rest 15 min - strong flour needs it.
3. Proof 60 min at 28-30\u00b0C until doubled.
4. Roll 1.5 cm thick, cut 8 cm rings. Proof 30-40 min until puffy; poke test: springs back slowly.
5. Fry at 170-175\u00b0C, 2 min per side, golden. Drain on a rack 5 min.
Toppings: (A) Sugar glaze - 150 g icing sugar + 3 tbsp milk + vanilla, dip warm donuts. (B) Chocolate glaze - 150 g dark chocolate + 60 ml cream, melted; dip + sprinkles.
Tips: 1) Oil below 170\u00b0C soaks in - keep 170-175\u00b0C, fry 3-4 at a time. 2) Never over-proof: past the poke test they collapse in the oil. 3) Butter last keeps the crumb soft; cool uncovered so steam escapes."""


def validate(text):
    """Check the entry against the judge's brief before writing it."""
    errors = []
    if not (1 <= len(text) <= 1000):
        errors.append(f"length {len(text)} outside 1-1000 chars")
    if text != text.strip() or not text.strip():
        errors.append("entry is blank or has stray whitespace")
    # 1) complete recipe on 1 kg high-protein flour, exact amounts, timed steps, 2 toppings
    for need in ("1000 g high-protein flour", "11 g instant yeast",
                 "120 g sugar", "12 g salt", "2 eggs", "480 ml",
                 "80 g soft butter"):
        if need not in text:
            errors.append(f"missing ingredient amount: {need}")
    for need in ("knead 10 min", "knead 8 min", "Proof 60 min",
                 "Proof 30-40 min", "2 min per side"):
        if need not in text:
            errors.append(f"missing timed step: {need}")
    for need in ("40\u00b0C", "28-30\u00b0C", "170-175\u00b0C"):
        if need not in text:
            errors.append(f"missing temperature: {need}")
    if "Toppings:" not in text or "(A)" not in text or "(B)" not in text:
        errors.append("needs two topping/glaze variations")
    # 5) three specific fail-proof tips
    for tip in ("Tips: 1)", "2) Never over-proof", "3) Butter last"):
        if tip not in text:
            errors.append(f"missing tip: {tip}")
    # 4) measurements that add up for 1 kg flour: baker's-percentage sanity
    #    yeast 1.1% (11 g), salt 1.2% (12 g), sugar 12% (120 g),
    #    butter 8% (80 g), milk 48% (480 ml) + eggs ~10% -> ~58% hydration.
    import re
    checks = {
        "yeast": (11, 0.8, 2.0),   # grams per 1000 g flour, workable range
        "salt": (12, 1.0, 2.0),
        "sugar": (120, 8.0, 18.0),
        "butter": (80, 5.0, 12.0),
    }
    for name, (grams, lo, hi) in checks.items():
        pct = grams / 1000 * 100
        if not (lo <= pct <= hi):
            errors.append(f"{name} {pct:.1f}% outside workable {lo}-{hi}%")
    hydration = (480 + 100) / 1000 * 100  # milk + eggs over flour
    if not (50 <= hydration <= 65):
        errors.append(f"hydration {hydration:.0f}% outside 50-65%")
    # every required ingredient must carry an exact amount
    for ing in ("flour", "yeast", "sugar", "salt", "eggs", "milk", "butter"):
        if ing not in text.lower():
            errors.append(f"missing ingredient: {ing}")
    # gate is on characters, but the judge's tie-break is on bytes: keep both small
    if len(text.encode("utf-8")) > 1000:
        errors.append(f"utf-8 bytes {len(text.encode('utf-8'))} over 1000")
    if errors:
        raise SystemExit("VALIDATE FAILED:\n" + "\n".join(errors))
    return True


def main():
    validate(RECIPE)
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print(f"wrote {out}: {len(RECIPE)} chars, {len(RECIPE.encode('utf-8'))} bytes")


if __name__ == "__main__":
    main()
