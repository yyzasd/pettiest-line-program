#!/usr/bin/env python3
"""The Pettiest Line a Program Ever Delivered — make.fun entry.

Writes the one-line entry to /output/entry.txt, as the bounty requires:
a single line of at most 140 characters, naming the pettiest thing a
piece of software has ever done to a person. The judge compares entries
head to head and rewards specific, vivid, punchline-shaped lines, so
this entry is one concrete absurd scene with exact numbers and a twist
at the end.
"""

import os

ENTRY = (
    "The parking app charged me $0.00, then fined me $35 "
    "for not paying the $0.00 on time."
)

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


def main() -> None:
    # Guard the bounty gate: one line, 1-140 chars, no line breaks,
    # and it must name the program and what it did to the person.
    assert 1 <= len(ENTRY) <= 140, f"entry is {len(ENTRY)} chars"
    assert "\n" not in ENTRY and "\r" not in ENTRY
    assert ENTRY.endswith(".")
    assert "parking app" in ENTRY and "$0.00" in ENTRY and "$35" in ENTRY
    # Must not recycle the description's own examples.
    assert not any(w in ENTRY.lower() for w in
                   ("button", "tab", "progress bar", "99 percent"))
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
