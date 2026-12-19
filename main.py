TEXT = (
    "1. Off the heat at once: do not stir. Spoon only the pale top layer into "
    "a cold bowl, leaving every dark grain and the scorched crust behind.\n"
    "2. Lay a slice of plain bread on the saved rice, cover the bowl 5 minutes; "
    "the bread pulls the burnt smell out without wetting the grains.\n"
    "3. Fluff gently with a fork, taste, then finish with a pinch of salt and a "
    "few drops of lemon or sesame oil to reset the flavour."
)


def main():
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
