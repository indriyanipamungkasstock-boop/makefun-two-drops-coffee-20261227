"""Two Drops Left: The Passive-Aggressive Coffee Machine Note.

The joke: someone "kindly" left two drops of coffee in the pot instead of
brewing a fresh one, so the next person still has to brew an entire pot
for everyone. The note thanks them with exaggerated politeness -- the
classic office-kitchen passive-aggressive thank-you. The em dash in the
middle is the note's sigh: polite on the surface, pointed underneath.

Writes that single note to /output/entry.txt, exactly as the bounty
requires: one line, 127 characters, no trailing extra lines.
"""

from pathlib import Path

NOTE = (
    "Thank you for leaving two drops in the pot \u2014 so generous of you "
    "to save me a sip while I brew the entire next pot for everyone."
)

OUTPUT_PATH = Path("/output/entry.txt")


def write_note(path: Path, note: str) -> None:
    """Write the note as a single line, creating /output if needed."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(note + "\n", encoding="utf-8")


def main() -> None:
    write_note(OUTPUT_PATH, NOTE)


if __name__ == "__main__":
    main()
