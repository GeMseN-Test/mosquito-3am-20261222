import os

LINE = (
    "3:28 a.m. on your pillow, I bit your cheek. "
    "Your sleep app filed that slap as a gunshot."
)


def clean(text):
    # One line only: collapse any stray whitespace before writing.
    return " ".join(text.split())


def check(line):
    # The brief demands all three: a clock time, a room place, a bite spot.
    assert "3:28 a.m." in line, "missing the time"
    assert "pillow" in line, "missing the place in the room"
    assert "cheek" in line, "missing where it bit"
    assert 1 <= len(line) <= 100, len(line)
    assert "\n" not in line
    return line


def main():
    line = check(clean(LINE))
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
