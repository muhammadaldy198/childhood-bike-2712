"""Write one funny line about typing dots that stop."""

import os

LINE = (
    "Dad's dots stopped at 6:12; he'd already given my childhood bike "
    "to the neighbour's son."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140 and LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
