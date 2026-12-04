"""Scale a BROMA recipe to a target batch weight.

Usage:
    python tools/scale.py recipes/bases/dark-ganache-base.md 1500
"""
import sys

import yaml


def load_front_matter(path):
    with open(path, encoding="utf-8") as f:
        text = f.read()
    if not text.startswith("---"):
        sys.exit(f"{path}: no front matter found")
    _, fm, _ = text.split("---", 2)
    return yaml.safe_load(fm)


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    path, target = sys.argv[1], float(sys.argv[2])
    recipe = load_front_matter(path)
    items = recipe.get("ingredients") or []
    total = sum(float(i.get("grams") or 0) for i in items)
    if total == 0:
        sys.exit("Ingredient weights sum to zero.")

    factor = target / total
    width = max(len(i["name"]) for i in items)
    print(f"{recipe.get('title', path)} v{recipe.get('version', '?')}")
    print(f"Base {total:g} g -> {target:g} g (x{factor:.3f})\n")
    print(f"{'Ingredient'.ljust(width)}  {'%':>6}  {'grams':>8}")
    for i in items:
        g = float(i.get("grams") or 0)
        print(f"{i['name'].ljust(width)}  {g / total * 100:6.1f}  {g * factor:8.1f}")
    print(f"{'Total'.ljust(width)}  {100:6.1f}  {target:8.1f}")


if __name__ == "__main__":
    main()
