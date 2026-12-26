"""Write one text message from an empty coffee mug at 3 PM.

The entry is a single clean office-comedy line, written to the exact
path the grader reads: /output/entry.txt
"""

from pathlib import Path

ENTRY = (
    "It's 3 PM. Empty since noon, I've been demoted to pen holder. "
    "Refill me, or I tell the printer every secret you've ever "
    "muttered into me."
)

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 160


def validate(text: str) -> str:
    """Enforce the gate: one non-blank line of 1 to 160 characters."""
    if not text.strip():
        raise ValueError("entry must not be blank")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over {MAX_CHARS}")
    return text


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(validate(ENTRY), encoding="utf-8")


if __name__ == "__main__":
    main()
