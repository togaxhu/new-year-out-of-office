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


def _write_atomically(path: str, text: str) -> None:
    """Write ``text`` to ``path`` atomically (UTF-8, fsync, os.replace).

    Writing via a temp file in the same directory means a crash or a
    concurrent reader can never observe a half-written entry.txt; the
    gate only ever sees either the old file or the complete new one.
    """
    directory = os.path.dirname(os.path.abspath(path))
    tmp_path = os.path.join(directory, ".entry.txt.tmp")
    try:
        with open(tmp_path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(text)
            fh.flush()
            os.fsync(fh.fileno())
        os.replace(tmp_path, path)
    except OSError:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise


def main() -> None:
    # Gate contract: /output/entry.txt must hold exactly one sentence of
    # 1-280 characters. The single trailing newline written below is file
    # framing, not part of the sentence, so LINE itself is checked here.
    assert 1 <= len(LINE) <= 280, f"line must be 1-280 chars, got {len(LINE)}"
    assert LINE.count(".") == 1 and LINE.endswith("."), (
        f"line must be one sentence ending in a single period: {LINE!r}"
    )
    text = LINE + "\n"
    try:
        os.makedirs("/output", exist_ok=True)
        _write_atomically("/output/entry.txt", text)
    except OSError:
        _write_atomically("entry.txt", text)


if __name__ == "__main__":
    main()
