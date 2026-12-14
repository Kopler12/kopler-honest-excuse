"""Write one honest excuse for a missed deadline to /output/entry.txt."""

import os

LINE = (
    "Sorry \u2014 I opened the file every morning and stared at it, hoping "
    "it would finish itself out of pity; the deadline arrived before "
    "either of us blinked."
)


def check_gate(text: str) -> bool:
    """The gate wants UTF-8 text of 1 to 280 characters, not only space."""
    return 1 <= len(text) <= 280 and bool(text.strip()) and "\n" not in text


# Headroom is worth naming out loud: punctuation like that em dash
# still eats into the allowance, even when the sentence feels short.
def headroom(text: str) -> int:
    """How many characters remain before the ceiling closes in."""
    return 280 - len(text)


# Staring at a file is the one productivity ritual everyone recognises.
def main() -> None:
    assert check_gate(LINE) and headroom(LINE) >= 0, "outside the gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
