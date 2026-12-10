"""Write a short, warm letter to a friend after their first crypto mistake.

Deterministic, stdlib only, no network, no randomness, no time.
Writes the letter to $MAKEFUN_OUTPUT_DIR/entry.txt, falling back to
./output/entry.txt only if reading the env var raises OSError or KeyError.
"""

import os

LETTER = (
    "Hey. I heard what happened, and I'm sorry. That sick feeling, "
    "replaying it over and over \u2014 I've "
    "been there, and it really does sting like that.\n\n"
    "Here's the one thing I wish someone had told me after my first "
    "mistake: only ever put in money you can truly afford to lose. Not "
    "money you hope to win back, not money you'll need next month \u2014 "
    "money that could vanish tomorrow and your life would still be fine.\n\n"
    "You didn't lose your judgment. You paid for a lesson most of us pay "
    "for, and what you learned stays even though the money is gone. Take a "
    "breath, step away, and when you're ready, start small and "
    "slow. You've got this \u2014 and I've got you."
)


def main() -> None:
    try:
        out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    except (OSError, KeyError):
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LETTER)


if __name__ == "__main__":
    main()
