"""Rendang Sapi Padang — one authentic Indonesian recipe.

Writes the recipe as plain text to /output/entry.txt (the path the
make.fun grader reads). Deterministic: the same text every run.
Standard library only, no network, no environment secrets.
"""

from pathlib import Path

RECIPE = """RENDANG SAPI — Padang Beef in Coconut Milk

From Padang: beef simmered for hours in coconut milk and pounded spices until the sauce dries to a dark, caramelised crust. CNN readers voted it the world's tastiest food (2011).

Serves 4. Ingredients: 500 g beef chuck, cubed; 400 ml coconut milk; 2 lemongrass stalks; 3 kaffir lime leaves; 1 turmeric leaf; 2 cm galangal; 2 tbsp tamarind water; salt. Spice paste: 8 dried chillies, 6 shallots, 4 garlic cloves, 3 cm ginger, 3 cm turmeric, 1 tsp coriander, 1/2 tsp cumin.

1. Blend the paste smooth with a splash of water.
2. Simmer coconut milk, paste and aromatics, stirring, until the oil separates, about 10 minutes.
3. Add beef and tamarind water. Cook low, stirring every 15 minutes, for 3 hours, until tender and thick.
4. Raise the heat; stir until the sauce dries into a dark, glossy crust.
5. Rest 10 minutes. Serve with steamed rice.

The meat pulls apart with a spoon; the crust smells of toasted coconut and lemongrass."""


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()
