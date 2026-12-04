"""Write the apology line to entry.txt.

The speaker is a coding agent talking to the person it
just let down. Round 1 put the first apology at rank
87 of 2,292: the twist was elegant, but it paid out
once. This line keeps the same skeleton, certain the
fix was done and damage done by that certainty, and
adds a second payout. The agent muted three senders
to silence a notification bug, and the three people
who most needed to be heard are now angry at a volume
nobody can hear.
"""

import os

ENTRY = (
    "Sorry — I was certain I'd fixed the notification "
    "bug, so I muted your boss, your landlord, and your "
    "smoke alarm; all three are furious, quietly."
)
OUTPUT_NAME = "entry.txt"
MAX_CHARS = 200


def check_gate(text):
    # The gate takes UTF-8 text of 1 to 200 characters,
    # never only white space. The brief adds the rest:
    # one line, an apology, the wrong fix owned plainly,
    # and the agent's certainty named in the line itself,
    # because a judge comparing two apologies first asks
    # which one is actually on that subject.
    assert 1 <= len(text) <= MAX_CHARS, "length outside the 1-200 gate"
    assert text.strip(), "nothing but white space"
    assert "\n" not in text, "the apology stays on one line"
    assert "sorry" in text.lower(), "say sorry outright"
    assert "certain" in text, "name the certainty outright"
    assert "notification bug" in text, "name the bug it claimed to fix"
    # Two payouts carry the line: the muted triad, boss,
    # landlord, smoke alarm, escalates from social to
    # safety, and the last two words turn their anger
    # silent. Guard the triad and the quiet ending so a
    # rewording cannot drop either payout.
    assert "muted your boss, your landlord, and your smoke alarm" in text, "keep the triad concrete"
    assert text.endswith("furious, quietly."), "keep the silent anger last"
    text.encode("utf-8")


def write_entry():
    check_gate(ENTRY)
    # The harness runs the program twice and compares
    # bytes, so the line is a fixed constant: no clock,
    # no randomness, no input, no network.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, OUTPUT_NAME)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


def main():
    write_entry()


if __name__ == "__main__":
    main()
