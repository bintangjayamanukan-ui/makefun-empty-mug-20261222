"""Write one text from an empty desk mug begging for a 3 PM refill."""

import os

TEXT = (
    "hey. 3pm. i'm empty, my coffee ring has a coffee ring, and the plant "
    "just got watered. THE PLANT. refill me before i apply to be a pen cup."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(TEXT + "\n")


if __name__ == "__main__":
    main()
