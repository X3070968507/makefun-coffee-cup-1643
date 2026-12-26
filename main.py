"""Write one text message from an empty coffee mug at 3 PM.

The entry is a single clean office-comedy line, written to the exact
path the grader reads: /output/entry.txt
"""

from pathlib import Path

ENTRY = (
    "It's 3 PM. I've been empty since noon, holding your pens like a "
    "hostage negotiator. Refill me, or I start telling the printer "
    "your secrets."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
