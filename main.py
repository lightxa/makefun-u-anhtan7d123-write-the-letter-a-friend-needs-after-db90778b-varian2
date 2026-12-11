#!/usr/bin/env python3
"""Write a short letter to a friend after a first crypto mistake."""

from pathlib import Path

OPENING = """Hey,

I'm not going to say it's only money, because at your kitchen table last night, with two mugs going cold between us, it clearly wasn't. It was savings you had counted twice, sent to the wrong place, and the shame of having to tell anyone.
"""

LESSON = """
Here is the one thing I wish someone had told me after mine: hurry is the real thief. Every bad click I made came when I felt rushed and too embarrassed to ask. So next time, read the address out loud and let a question feel awkward for ten seconds. That is far cheaper than regret.
"""

CLOSING = """
Eat something and sleep. In daylight we will look at it together, calmly, one step at a time. You made a mistake, friend. You are not one.
"""


def main() -> None:
    letter = OPENING + LESSON + CLOSING
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(letter, encoding="utf-8")


if __name__ == "__main__":
    main()
