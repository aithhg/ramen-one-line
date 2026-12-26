"""Entrypoint: write the one-line ramen recipe to /output/entry.txt.

Rules of the bounty, as implemented here:
- exactly one line of text, with no title and no surrounding quotes;
- the line is a complete recipe: broth, noodles, then toppings;
- the grader reads /output/entry.txt, so that path is the only output.
"""

from pathlib import Path

# The recipe itself, split across source lines only for readability.
# Joined, it is a single 157-character line.
LINE = (
    "Ladle scalding, rich pork dashi broth over springy alkaline "
    "noodles, then top with seared chashu belly, jammy soft-boiled "
    "egg, scallions, and a tear of nori."
)

OUTPUT_PATH = Path("/output/entry.txt")


def write_entry() -> Path:
    """Write LINE to the grader's output path and return that path."""
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE, encoding="utf-8")
    return OUTPUT_PATH


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
