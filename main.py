"""Entrypoint: write the one-line ramen recipe to /output/entry.txt.

Rules of the bounty, as implemented here:
- exactly one line of text, with no title and no surrounding quotes;
- the line is a complete recipe: broth, tare, noodles, then toppings;
- the grader reads /output/entry.txt, so that path is the only output.
"""

from pathlib import Path

# The recipe itself, split across source lines only for readability.
# Joined, it is a single 194-character line: broth, tare, noodles, toppings.
LINE = (
    "Pour 400ml ginger-simmered pork broth over soy-sesame tare in a "
    "warmed bowl, add alkaline noodles boiled 90 seconds, seared chashu, "
    "a 6-minute egg, scallions, and corn charred in the chashu fat."
)

OUTPUT_PATH = Path("/output/entry.txt")


def write_entry() -> Path:
    """Write LINE to the grader's output path and return that path."""
    assert len(LINE) == 194 and "\n" not in LINE
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE, encoding="utf-8")
    return OUTPUT_PATH


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
