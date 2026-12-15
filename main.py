"""The Fridge Texts at 3AM - one-line entry writer.

Writes the fridge's 3 a.m. text message to /output/entry.txt as a
single line of at most 160 characters.
"""

import os

TEXT = (
    "u up? you put the empty juice carton back again. "
    "i'm your fridge, not a trash can with a lightbulb."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")

def validate(text):
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 160, "entry must be 1-160 characters"
    return text


def main():
    text = validate(TEXT)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    print(text)


if __name__ == "__main__":
    main()
