"""Write the honest appliance error entry to /output/entry.txt."""

import os

# A fridge confessing it has stopped refrigerating: the fault comes
# first, then the flat admission of what it has actually been doing.
ENTRY_TEXT = "ERROR: I am 12 degrees too warm. I have been a cupboard with a light for three days."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
