#!/usr/bin/env python3
"""The Pettiest Line a Program Ever Delivered — make.fun entry.

Writes the one-line entry to /output/entry.txt, as the bounty requires:
a single line of at most 140 characters, naming the pettiest thing a
piece of software has ever done to a person. The judge compares entries
head to head and rewards specific, vivid, punchline-shaped lines, so
this entry is one concrete absurd scene with exact numbers and a twist
at the end.
"""

import argparse
import os
import sys

ENTRY = (
    "The parking app charged me $0.00, then fined me $35 "
    "for not paying the $0.00 on time."
)

MAX_CHARS = 140
FORBIDDEN_PHRASES = ("button", "tab", "progress bar", "99 percent")

# Why this line, over the other drafts:
# - "The thermostat let me turn the heat up, waited until I left the
#   room, then quietly set it back to 68." A real small betrayal with
#   a specific number, but "smart home disobeys you" is a familiar
#   shape and the punch is a shrug, not a twist.
# - "My fitness tracker gave me 10,000 steps while I slept, then
#   docked me 200 for getting up to pee." Funny numbers, but the
#   "docked me" mechanic is muddy — a tracker does not dock steps,
#   so the joke needs explaining.
# - Chosen line: a $0.00 charge followed by a $35 fine for not paying
#   $0.00 is pettiness you can see in the numbers alone; the program
#   did something to a person (fined them) over literally nothing,
#   and every clause tightens it. Setup, escalation, punch.
# Deliberately NOT reused from the bounty description: no dialog
# button sliding away, no update reopening a closed tab, no progress
# bar restarting at 99 percent — those are the examples everyone
# else will copy.


def validate_entry(entry: str) -> int:
    """Check the entry against the bounty gate.

    Returns the entry length. Raises ValueError with a specific
    message on the first failing rule, so a bad entry fails loudly
    instead of silently writing an invalid file.
    """
    if not entry:
        raise ValueError("entry is empty")
    if len(entry) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(entry)} chars, over the {MAX_CHARS}-char limit"
        )
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line, no line breaks")
    if not entry.endswith("."):
        raise ValueError("entry must end with a period")
    for required in ("parking app", "$0.00", "$35"):
        if required not in entry:
            raise ValueError(f"entry must name the program and the fine: missing {required!r}")
    # Must not recycle the description's own examples.
    lowered = entry.lower()
    for phrase in FORBIDDEN_PHRASES:
        if phrase in lowered:
            raise ValueError(f"entry reuses the bounty description's example: {phrase!r}")
    return len(entry)


def write_entry(entry: str, path: str = "/output/entry.txt") -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(entry)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check",
        action="store_true",
        help="validate the entry only, without writing /output/entry.txt",
    )
    args = parser.parse_args(argv)
    try:
        length = validate_entry(ENTRY)
    except ValueError as exc:
        print(f"invalid entry: {exc}", file=sys.stderr)
        return 1
    if args.check:
        print(f"entry OK: {length} chars, 1 line")
        return 0
    write_entry(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
