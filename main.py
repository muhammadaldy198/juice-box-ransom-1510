"""Write one late-to-work excuse to the entry file.

Setup, then the payoff: the toddler who hid the keys also runs
the ransom economy, and the price is one juice box.
"""

import os

SETUP = "Sorry I'm late: my neighbor's toddler hid my car keys, "
PAYOFF = "then charged me a juice box for the treasure map."
# 104 characters: inside the 140 cap.
LINE = SETUP + PAYOFF


def main() -> None:
    """Write the single line, with no trailing newline."""
    # Both grader runs must write identical bytes.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
