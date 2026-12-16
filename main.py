import os

ENTRY = """1. Minutes 0-2: ladle 1 litre of mostly-liquid broth into a jug to freeze as seasoned stock; refill the pot with 1 litre hot water.
2. Minutes 2-12: add 2 small-diced potatoes, 100g small pasta and 300g chopped vegetables; simmer 10 minutes, stirring twice.
3. Minutes 12-15: stir in 200g frozen peas or greens; simmer 3 minutes.
4. Minutes 15-18: add 1 tablespoon lemon juice or vinegar, 2 tablespoons olive oil, black pepper and chopped herbs. Taste; if still harsh, stir in 250ml hot water. Rest 2 minutes and serve.
Why it works: removing a third of the salty broth and adding unsalted bulk cuts the salt in every spoonful.
"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
