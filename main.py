"""Emit the Friday-deploy one-liner entry."""

import os

ENTRY = (
    "I deployed Friday at 4:59; the rollback button is now my emergency "
    "contact and my weekend has a status page."
)


MAX_CHARS = 140


def entry_text() -> str:
    words = ENTRY.split()
    text = " ".join(words).strip()
    if "\n" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry length {len(text)} outside 1..{MAX_CHARS}")
    return text


def write_entry(path: str = "/output/entry.txt") -> str:
    text = entry_text()
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    return text


def main() -> None:
    print(write_entry())


if __name__ == "__main__":
    main()
