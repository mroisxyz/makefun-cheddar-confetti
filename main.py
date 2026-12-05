import os

ENTRY = "Cheddar Confetti Scramble\nServes 1 · 10 minutes · one pan\n\nIngredients\n- 3 eggs\n- 1 cup frozen peas, corn and diced carrot\n- 1 big handful frozen spinach\n- 30 g cheddar (or any hard cheese), grated\n- 1 tsp oil or butter\n- 1/4 tsp salt, black pepper, pinch of chilli flakes\n- 1 slice bread, toasted\n\nSteps\n1. Heat the oil in a pan on medium. Add the frozen veg and cook 4 minutes, stirring, until hot and no water pools.\n2. Toss in the spinach, cook 1 minute more until wilted.\n3. Whisk the eggs with the salt, pepper and chilli in a mug.\n4. Turn the heat to low, pour the eggs over the veg, and stir slowly for 1 minute.\n5. Scatter the cheese on top, fold twice, and pull the pan off the hob while the eggs still look a little glossy.\n6. Pile onto the toast, and eat it straight from the pan if you like.\n\nProtein: about 24 g per serving (3 eggs ~18 g, cheddar ~7 g, veg ~1 g).\n"

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
path = os.path.join(out, "entry.txt")
with open(path, "w", encoding="utf-8") as f:
    f.write(ENTRY)
