"""Write one short, warm letter to a friend after their first crypto mistake.

The program writes the letter to ``entry.txt`` inside the directory named by
the ``MAKEFUN_OUTPUT_DIR`` environment variable. Only if writing there fails
with an OSError does it fall back to an ``output/`` directory next to this
file. The letter is one honest lesson plus encouragement, kept under the
700-character cap.
"""

import os
from pathlib import Path

LETTER = (
    "Hey. I heard what happened, and I know that hollow feeling -- I've sat "
    "with it too, staring at a number that used to be bigger, wondering how "
    "I let it happen."
    "\n\n"
    "Here's the one thing I wish someone had told me my first time: the "
    "money is gone, but it isn't a verdict on you. The real mistake wasn't "
    "trying. It was putting in more than I could afford to lose before I "
    "understood what I was holding. Next time, only risk what you can walk "
    "away from -- then a loss is a lesson instead of a panic."
    "\n\n"
    "You're not stupid. You're just early, and early is when these lessons "
    "are cheapest. Breathe. This one stings, it doesn't define you -- and "
    "next time, you'll know."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        try:
            path = Path(output_dir) / "entry.txt"
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(LETTER, encoding="utf-8")
            return
        except OSError:
            pass
    # Repo-relative fallback, reached only when the env var is unset or the
    # write above raised OSError.
    fallback = Path(__file__).resolve().parent / "output" / "entry.txt"
    fallback.parent.mkdir(parents=True, exist_ok=True)
    fallback.write_text(LETTER, encoding="utf-8")


if __name__ == "__main__":
    main()
