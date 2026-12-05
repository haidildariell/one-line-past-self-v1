"""One line to your past self before that trade.

Writes the entry line to /output/entry.txt. Standard library only,
deterministic, no external reads, no network.
"""

import os

ENTRY_DATE = "May 7, 2022"
ENTRY_AMOUNT = "$42,000"
ENTRY_BODY = (
    "pull your $42,000 out of Anchor before the UST depeg turns your "
    "'safe' yield into a spreadsheet full of zeros and a panic text "
    "to your mom."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def build_entry():
    """Assemble the single entry line from its dated parts."""
    return ENTRY_DATE + ": " + ENTRY_BODY


def validate_entry(line):
    """Entry must be exactly one line of 1-280 characters."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 280:
        raise ValueError("entry must be 1-280 characters")
    return line


def main():
    line = validate_entry(build_entry())
    try:
        os.makedirs(OUTPUT_DIR, exist_ok=True)
    except OSError:
        pass
    try:
        with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
            handle.write(line + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
