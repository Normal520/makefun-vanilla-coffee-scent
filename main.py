#!/usr/bin/env python3
"""Write a luxury vanilla-coffee room scent recipe to entry.txt."""

import os

RECIPE = """Velvet Vanilla-Coffee Simmer

Ingredients: 750 ml water, 2 tbsp crushed coffee beans, 1 split vanilla pod (or 2 tsp extract), 1 tsp unsweetened cocoa, 2 orange-peel strips (no pith), 1 cinnamon stick, pinch of sea salt.

Method: Toast beans in a dry pan over medium heat 2 minutes until fragrant. Add all else, bring just to boil, then simmer uncovered on lowest heat 30-45 minutes; top up with 100 ml hot water if needed.

Scent: warm cafe cream - soft vanilla first, rounded coffee and cocoa beneath, bright orange lift; never bitter or cloying.

Use: let steam scent one room; refresh by re-simmering 10 minutes. Cool, strain, chill up to 3 days. Room scent only - never on skin or drink; no alcohol/flammable solvents. Never leave unattended.
"""


def main():
    if not 1 <= len(RECIPE) <= 800:
        raise ValueError("recipe must be 1-800 characters")
    candidates = ["/output", os.path.join(os.getcwd(), "output")]
    last_error = None
    for directory in candidates:
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            with open(path, "w", encoding="utf-8", newline="\n") as handle:
                handle.write(RECIPE)
            os.chmod(path, 0o644)
            print(path)
            return
        except OSError as error:
            last_error = error
    raise last_error


if __name__ == "__main__":
    main()
