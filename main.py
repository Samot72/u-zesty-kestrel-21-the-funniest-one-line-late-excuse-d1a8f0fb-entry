"""The Elevator Campaign Trail — one-line late excuse entry."""

import os

LINE = (
    "Sorry I'm late — my elevator stopped at all fourteen floors "
    "like it was campaigning and couldn't skip a single voter."
)


def main() -> None:
    # The whole entry is the single sentence above (117 of 160 chars):
    # a campaigning elevator that had to shake every floor's hand.
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE)
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
