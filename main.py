"""Entry for make.fun's "The End Is Nigh: Funniest Doomsday Prediction" bounty.

Writes our line to /output/entry.txt. The line is:

    The world will end on 29 February 2028, a date so rare that even the
    apocalypse could only get itself booked once every four years.

A committed end date, a genuinely rare one, and the joke is that the end of
the world is subject to the same booking problem as a leap-day birthday:
it could only ever happen once every four years.
"""

from pathlib import Path

LINE = (
    "The world will end on 29 February 2028, a date so rare that even the "
    "apocalypse could only get itself booked once every four years."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")
    print(f"wrote {out}: {LINE!r} ({len(LINE)} characters)")


if __name__ == "__main__":
    main()
