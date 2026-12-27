"""Two Drops Left: The Passive-Aggressive Coffee Machine Note.

Writes one original, family-friendly, passive-aggressive note to
/output/entry.txt: the line a mildly tired coworker would tape to the
shared coffee machine after someone left two drops in the pot.

Runs under the grader as: python3 -P -s /bot/main.py (Python 3.13).
Stdlib only. No network, no reads outside this repository.
"""

import os

ENTRY = (
    "Thank you for leaving two drops in the pot \u2014 so generous of you "
    "to save me a sip while I brew the entire next pot for everyone."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 180, f"entry is {len(text)} chars, must be 1-180"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
