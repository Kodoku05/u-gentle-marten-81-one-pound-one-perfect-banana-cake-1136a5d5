"""Write the five-pound banana cake entry using only the standard library."""

import os
from pathlib import Path


RECIPE = """Five-pound banana cake
Base: plain flour 1 lb (454 g); softened butter 1 lb (454 g); sugar 1 lb (454 g); eggs 1 lb (454 g shelled weight; about 8 large eggs); bananas 1 lb (454 g peeled weight; about 4-5 very ripe, black-spotted). Extras: 2 tsp baking powder, 1 tsp salt, 2 tsp vanilla.
1. Heat oven to 160C/325F. Grease and line two 23x13 cm (9x5 in) loaf pans.
2. Cream butter/sugar 4-5 min until pale. Beat in eggs one at a time, then vanilla. Mash bananas. Mix flour, powder, salt; fold in 3 additions alternating with banana. Stop at no flour streaks.
3. Divide evenly; level. Bake 55-65 min; test from 55: centre skewer clean or a few moist crumbs, top springs back, sides pull away. Cool in pans 15 min; turn onto rack.
Fine, tender crumb; warm butter aroma; honeyed banana; deep-golden top.
Variations: add 100 g dark chocolate chips; OR zest of 2 oranges.
Tips: stop at moist crumbs to avoid dryness; level batter for even rise; fragrant black-spotted fruit gives full banana flavour.
"""


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()
