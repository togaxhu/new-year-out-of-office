#!/usr/bin/env python3
"""Write the funniest one-sentence New Year's Day out-of-office reply.

The line is a genuine auto-reply a real team could leave switched on for
the day: it names the holiday, winks at the auto-reply moment itself and
at the sender emailing on New Year's Day, and lands its joke on the robot
having better work-life boundaries than either human in the exchange.
"""

import os

# Revised wording: a colon after "congratulations" sets up the punch, and
# "answered by" beats "received by" because this very auto-reply is the
# answer the sender just got.
LINE = (
    "I'm out for New Year's Day, so congratulations: your first email of "
    "the year has been answered by a robot with better work-life "
    "boundaries than either of us."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280, len(LINE)
    assert LINE.count(".") == 1 and LINE.endswith("."), LINE
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
