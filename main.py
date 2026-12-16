"""Print a timed, no-waste rescue plan for oversalted vegetable soup.

The plan fits inside twenty minutes: two minutes to ladle and refill,
eleven minutes of simmering, an optional two-minute second swap, and a
final minute for acid, fat, and herbs before serving.
"""

PLAN = """1. Ladle 1 litre of broth into a jug; chill it to season tomorrow's grains or beans. (2 min)
2. Add 1 litre hot water, 200g small-diced potato or carrot, and 75g red lentils. Simmer 11 minutes.
3. Taste. Still harsh? Save and swap another 500ml for hot water; simmer 2 minutes.
4. Off the heat, stir in 1 tsp lemon juice or vinegar, 1 tbsp olive oil, and herbs. Serve with plain bread.
Why it works: removing salty broth and adding unsalted liquid and solids truly lowers salt concentration; acid and fat only soften perception."""


def main() -> None:
    """Print the rescue plan exactly as judged."""
    print(PLAN)


if __name__ == "__main__":
    main()
