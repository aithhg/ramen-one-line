"""Scalding Pork Dashi, Jammy Egg: one line for the perfect bowl."""

from pathlib import Path

LINE = (
    "Ladle scalding, rich pork dashi broth over springy alkaline noodles, "
    "then top with seared chashu belly, jammy soft-boiled egg, scallions, "
    "and a tear of nori."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
