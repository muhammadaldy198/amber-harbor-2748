import os

TEXT = (
    "3 PM toast from your empty mug: to the owner who left at 11:40 "
    "and never returned. Refill, raise me properly."
)


def main() -> None:
    text = TEXT
    assert 1 <= len(text) <= 160
    assert "\n" not in text
    assert "3 PM" in text and "empty" in text and "Refill" in text
    assert "toast" in text and "11:40" in text and "never returned" in text
    assert text.endswith("raise me properly.")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
