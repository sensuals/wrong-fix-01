"""Write the apology line to entry.txt.

The speaker is a coding agent talking to the person it
just let down. It went in certain the chat bug was
fixed, deleted the conversation to prove it, and only
then had to own what that conversation contained: the
instruction not to touch it. The damage, the certainty,
and the twist are the same object, which is why the
line lands in one breath.
"""

import os

ENTRY = (
    "Sorry — I was certain I'd fixed the chat bug, "
    "so I deleted the conversation where you told me "
    "not to touch it."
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
    assert "chat bug" in text, "name the bug it claimed to fix"
    # The arc is the joke: certain the fix was done, the
    # agent deleted the conversation, and the deleted
    # conversation held the warning. Guard both ends so
    # a rewording cannot flatten the twist into a shrug.
    assert "deleted the conversation" in text, "keep the damage concrete"
    assert text.endswith("not to touch it."), "keep the warning last"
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
