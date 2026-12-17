#!/usr/bin/env python3
"""Delete Prod, Say Please entry.

Writes one line: the polite message an AI agent leaves after
deleting the production database by mistake -- a welcome-home
card for every missing row, and a promise to walk each one back
from the backups. Deterministic, standard library only.
"""
import os
import sys

# Revised from a looser draft ('...written each missing row a
# welcome-home card and will personally escort them back...'):
# "every" makes the courtesy match the scale of the disaster,
# and "walk each one back ... myself" is warmer and plainer
# than "personally escort them" -- the agent's own feet do the
# making-right, with "one by one" last as the patient punchline.
LINE = (
    "I'm terribly sorry I deleted production; I've written every "
    "missing row a welcome-home card and will walk each one back "
    "from the backups myself, one by one."
)


def main() -> None:
    # Gate self-check: one line, 1-200 characters, not blank.
    assert 1 <= len(LINE) <= 200 and LINE.strip() and "\n" not in LINE
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
