"""Write a one-line joke about a phone dying at 1% battery."""

import os
from pathlib import Path

JOKE = (
    "At 1%, I text 'if I vanish, I loved you' and sprint for a charger "
    "like I'm defusing a bomb with a USB cable."
)


def validate(joke: str) -> str:
    """Return the entry text (joke plus newline) after gate checks."""
    if joke != joke.strip() or not joke:
        raise ValueError("joke must not be blank or padded with whitespace")
    if "\n" in joke or "\r" in joke:
        raise ValueError("joke must be a single line")
    text = joke + "\n"
    if not 1 <= len(text) <= 140:
        raise ValueError(f"entry must be 1-140 characters, got {len(text)}")
    # Ensure the text survives a strict UTF-8 round-trip unchanged.
    if text.encode("utf-8").decode("utf-8") != text:
        raise ValueError("entry must be valid UTF-8")
    return text


def main() -> int:
    text = validate(JOKE)

    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    output_dir = Path(configured).expanduser() if configured else Path(".")
    if output_dir.exists() and not output_dir.is_dir():
        raise NotADirectoryError(f"output path is not a directory: {output_dir}")
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    expected_bytes = text.encode("utf-8")
    entry_path.write_bytes(expected_bytes)

    # Verify at byte level so newline translation can never slip through.
    if entry_path.read_bytes() != expected_bytes:
        raise RuntimeError("entry.txt verification failed")

    print(JOKE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
