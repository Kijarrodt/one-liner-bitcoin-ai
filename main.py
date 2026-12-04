"""A tiny script that saves a one-line joke about Bitcoin and AI trading.

The program holds a single sentence poking fun at price predictions and
at trading bots that act first and ask questions later, then drops that
sentence into a plain text file so it can be picked up by whatever reads
it next. The whole point is the joke itself: predictions age badly, and
the bots trading on them are confident right up until they are confused.
"""

import os
import stat

LINE = "Next week, Bitcoin will do what it always does — ignore every prediction, including this one — while AI agents quietly buy the dip, sell the top, and then ask a human what just happened."

OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")


def main():
    """Write the one-liner to the output file."""
    if not 1 <= len(LINE) <= 280:
        raise ValueError("LINE must be between 1 and 280 characters long")

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_FILE, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    os.chmod(OUTPUT_FILE, 0o644)


if __name__ == "__main__":
    main()
