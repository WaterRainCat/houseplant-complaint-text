#!/usr/bin/env python3
"""Emit a one-line complaint from an unwatered houseplant.

The contest entry is a single passive-aggressive text, capped at 158
characters. It lands in $OUTPUT_PATH when that variable is set, and in
/output/entry.txt otherwise. Only the standard library is used.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "Day 7 without water. It's fine — tell the cactus he's your favorite "
    "now; I'll just become potpourri with abandonment issues."
)

CHARACTER_LIMIT = 158
DEFAULT_DESTINATION = "/output/entry.txt"


class EntryProblem(ValueError):
    """Raised when the entry breaks one of the contest rules."""


def check_entry(candidate):
    """Enforce the entry rules, returning the candidate unchanged.

    Rules: non-blank, exactly one line, at most CHARACTER_LIMIT
    characters, and representable in UTF-8.
    """
    if candidate.strip() == "":
        raise EntryProblem("entry is blank")
    if candidate != candidate.strip():
        raise EntryProblem("entry has leading or trailing whitespace")
    if candidate.count("\n") or candidate.count("\r"):
        raise EntryProblem("entry spans more than one line")
    if len(candidate) > CHARACTER_LIMIT:
        raise EntryProblem(
            "entry has %d characters; limit is %d"
            % (len(candidate), CHARACTER_LIMIT)
        )
    try:
        candidate.encode("utf-8")
    except UnicodeEncodeError as exc:
        raise EntryProblem("entry is not valid UTF-8 text") from exc
    return candidate


def destination():
    """Resolve where the entry should be written."""
    configured = os.environ.get("OUTPUT_PATH")
    return Path(configured) if configured else Path(DEFAULT_DESTINATION)


def publish(text, target):
    """Write text plus a trailing newline, creating parent folders."""
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes((text + "\n").encode("utf-8"))
    return target


def run():
    publish(check_entry(ENTRY), destination())
    return 0


if __name__ == "__main__":
    sys.exit(run())
