"""Emit the Friday-deploy one-liner entry."""

import os

ENTRY = (
    "I deployed Friday at 4:59; the rollback button is now my emergency "
    "contact and my weekend has a status page."
)


def entry_text() -> str:
    text = " ".join(ENTRY.split()).strip()
    assert "\n" not in text
    assert 1 <= len(text) <= 140, len(text)
    return text


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(entry_text())
    print(entry_text())


if __name__ == "__main__":
    main()
