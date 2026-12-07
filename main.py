"""2027 chaos forecast entry.

The scene: it is 2027, and twelve cargo ships sit anchored off the
port for 41 days, unable to unload. On the dock, a dockworker looks
at the crowded sea and the empty shelves and sums the whole forecast
up in one sentence: the shelves are empty because the sea is full.

The entry is that single sentence, written to /output/entry.txt and
checked against the competition gate of 1 to 140 characters.
"""

import os

ENTRY = "In 2027 twelve cargo ships anchor off the port for 41 days, and the dockworker says, 'The shelves are empty because the sea is full.'"

MIN_LENGTH = 1
MAX_LENGTH = 140


def validate_entry(line: str) -> str:
    """Return the line unchanged when it fits the gate, else raise."""
    length = len(line)
    if length < MIN_LENGTH or length > MAX_LENGTH:
        raise ValueError(
            "entry line must be %d to %d characters, got %d"
            % (MIN_LENGTH, MAX_LENGTH, length)
        )
    return line


def main() -> None:
    line = validate_entry(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(line + "\n")


if __name__ == "__main__":
    main()
