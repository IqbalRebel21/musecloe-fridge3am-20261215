import os

LINE = "u up? you put the empty juice carton back again. i'm your fridge, not a trash can with a lightbulb."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
