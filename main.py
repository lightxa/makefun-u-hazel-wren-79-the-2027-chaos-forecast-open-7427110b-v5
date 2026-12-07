"""The 2027 Chaos Forecast Open entry (variant 5).

Writes a single forecast line (at most 140 characters) to /output/entry.txt.
Pure standard library, deterministic, no network access at runtime.

Strategy: one photographable scene (cargo ships anchored off the port),
one precise figure (41 days), a trade mechanism (the jammed supply chain
empties the shelves), and a quotable line with a twist that lands in one
hearing. Different scene, figure and cadence from variants 1-4.
"""

FORECAST = (
    "In 2027 twelve cargo ships anchor off the port for 41 days, "
    "and the dockworker says, 'The shelves are empty because the sea is full.'"
)


def main() -> None:
    line = FORECAST.strip()
    if not line or len(line) > 140:
        raise ValueError("forecast line must be 1-140 characters")
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
