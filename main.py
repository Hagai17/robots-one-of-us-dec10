#!/usr/bin/env python3
"""Write the one-line joke entry for The Robots Moved In contest."""

from pathlib import Path

ENTRY = (
    "My robot vacuum moved in as a roommate: pays no rent, "
    "sleeps in the closet, and leaves sticky notes about my crumbs."
)

OUTPUT = Path("/output/entry.txt")


def validate(text: str) -> None:
    """Enforce the gate: UTF-8, 1-240 chars, one line, not only whitespace."""
    if not text.strip():
        raise ValueError("entry must not be blank")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if "\n" in text or "\r" in text or "\t" in text:
        raise ValueError("entry must be one line without tabs")
    if "  " in text:
        raise ValueError("entry must not contain double spaces")
    if not 1 <= len(text) <= 240:
        raise ValueError("entry must be 1-240 characters")
    text.encode("utf-8")


def main() -> None:
    validate(ENTRY)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
