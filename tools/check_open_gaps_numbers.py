#!/usr/bin/env python3
"""Fail if the Church Family Tree logs repeat an entry number or bring back the archived logs.

Two branches that each append an entry may take the same next number. Older
branches still carry the full logs that went to the Archive on 2026-12-31, and
merging one can restore them without a conflict. Entry numbers in Open-Gaps.md
start at FIRST, and Decision-Log.md no longer has the archived log's title.
"""
import collections
import re
import sys

FOLDER = "Build/Ministry/Features/Church-Family-Tree/"
LOGS = [FOLDER + "Open-Gaps.md"]
DECISIONS = FOLDER + "Decision-Log.md"
FIRST = 568
ARCHIVED_TITLE = "# Church Family Tree \u2014 Decision Log"


def numbers(text):
    return [int(m.group(1)) for m in re.finditer(r"^(\d+)\. ", text, re.M)]


def repeated(text):
    return sorted(n for n, c in collections.Counter(numbers(text)).items() if c > 1)


def archived(text):
    return sorted({n for n in numbers(text) if n < FIRST})


def main(paths, decisions=DECISIONS):
    failed = False
    for path in paths:
        with open(path, encoding="utf-8") as f:
            text = f.read()
        if repeated(text):
            failed = True
            print(f"{path}: entry numbers used twice: {repeated(text)}. Renumber the newer entry.")
        if archived(text):
            failed = True
            print(f"{path}: {len(archived(text))} entries numbered below {FIRST} belong to the archived log. Take them out.")
    if decisions:
        with open(decisions, encoding="utf-8") as f:
            if ARCHIVED_TITLE in f.read().split("\n"):
                failed = True
                print(f"{decisions}: the archived log is back in this file. Take it out and keep only the new entry.")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:], None) if sys.argv[1:] else main(LOGS))
