# BROMA — Recipe Development

Working repository for BROMA chocolate and café recipes: formulas, test batches, ingredient specs and techniques. Every change is versioned, so any recipe can be traced back to the trial that produced it.

## Layout

```
recipes/            Current formulas, one file per recipe
  bonbons/          Ganaches, pralinés, caramels, shells
  bars/             Bars, inclusions, origin tablets
  bases/            Shared components (ganache bases, pralinés, glazes)
  cafe/drinks/      Hot chocolate, mochas, cold drinks
  cafe/pastry/      Café pastry and baked goods
trials/             Dated batch logs — what was made, what changed, how it turned out
ingredients/        Spec sheets for each chocolate, fat, sugar, dairy, etc.
techniques/         Method notes (tempering, crystallisation, enrobing)
tools/              Helper scripts (recipe scaler)
photos/             Batch and finished-product photos
_templates/         Copy these to start a new file
```

## Workflow

1. **New idea:** copy `_templates/recipe.md` into the right `recipes/` folder, set `status: idea`.
2. **Make a batch:** copy `_templates/trial.md` to `trials/YYYY-MM-DD-recipe-id.md`. Record weights as actually used, conditions, and results.
3. **Update the formula:** edit the recipe, bump `version`, and add a line to its changelog pointing at the trial.
4. **Commit:** one commit per trial, e.g. `git commit -m "dark-ganache v3: invert 8%→10%, softer set (trial 2026-12-14)"`.
5. **Lock it:** when a recipe is production-ready, set `status: locked` and tag it: `git tag dark-ganache-v3`.

## Conventions

- **Weights in grams.** Percentages are of total batch weight unless noted.
- **Recipe IDs** are lowercase-hyphenated and match the filename (`dark-ganache-base.md`).
- **Status:** `idea` → `testing` → `locked` → `retired`.
- **Ingredients by product, not category.** "Valrhona Guanaja 70%", not "dark chocolate" — swapping brands changes a recipe.
- **Photos:** `photos/YYYY-MM-DD-recipe-id-01.jpg`.

## Scaling a recipe

```
python tools/scale.py recipes/bases/dark-ganache-base.md 1500
```

Prints the formula scaled to a 1500 g batch. Requires Python 3 and `pip install pyyaml`.
