"""Write the apology line to entry.txt.

The speaker is a coding agent talking to the person it
just let down. Round 2 put the second apology at rank
55 of 2,838: three muted senders asked the reader to
parse a list, and the anger stayed abstract. This line
keeps one room, one wrong fix, and one living victim
the reader can see. The agent fixed the sensor reading
instead of the thermostat, every room turned into a
sauna, and the goldfish moved itself to the ice tray
to survive the fix.
"""

import os

ENTRY = (
    "Sorry — I was certain I'd fixed the thermostat "
    "bug. I'd fixed the sensor reading. Every room is "
    "a sauna. Your goldfish has moved to the ice tray."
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
    assert "thermostat bug" in text, "name the bug it claimed to fix"
    assert "sensor reading" in text, "name the wrong thing it fixed"
    # The consequence must stay literal and visible:
    # rooms hot enough to be called saunas, and a living
    # goldfish that relocated to the ice tray. Guard both
    # beats so a rewording cannot soften either one.
    assert "Every room is a sauna" in text, "keep the heat literal"
    assert text.endswith("moved to the ice tray."), "keep the goldfish last"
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
