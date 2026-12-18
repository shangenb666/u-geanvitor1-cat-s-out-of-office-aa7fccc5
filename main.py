"""Cat's Out of Office entry.

Auto-reply with an already-done deed (passport on the floor,
second time) and a third party, Ana, warned about the hallway.
The entry text below is printed verbatim.
"""

ENTRY = "Out of office till Monday: your passport is already on the floor for the second time, and Ana the plant sitter has been warned about the hallway."


def main() -> None:
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY)
    except OSError:
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
