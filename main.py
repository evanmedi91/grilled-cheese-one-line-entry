"""Low, Slow, Shattering Crust - one-line grilled cheese entry, revised."""
import os

RECIPE = (
    "Mayonnaise edge to edge on thick sourdough, sharp cheddar plus a "
    "little mozzarella, lowest heat 4 minutes a side under a lid, rest "
    "1 minute, then slice."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(RECIPE + "\n")
    print(RECIPE)


if __name__ == "__main__":
    main()
