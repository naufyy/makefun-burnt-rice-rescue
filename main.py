import os

ENTRY = (
    "1. Turn off the heat and scoop the pale top layer into a bowl; never scrape the black crust. "
    "2. Lay a slice of white bread on the rice, lid on, for 10 minutes to soak up the smoky smell. "
    "3. Remove the bread, fluff gently with a fork, and keep covered until serving."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
