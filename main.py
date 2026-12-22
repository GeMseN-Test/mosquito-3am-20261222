import os

LINE = (
    "3:28 a.m. on your pillow, I bit your cheek. "
    "Your sleep app filed that slap as a gunshot."
)


def clean(text):
    # One line only: collapse any stray whitespace before writing.
    return " ".join(text.split())


def main():
    line = clean(LINE)
    assert 1 <= len(line) <= 100, len(line)
    assert "\n" not in line
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
