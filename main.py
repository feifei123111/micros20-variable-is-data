#!/usr/bin/env python3
"""Why Every Variable Is Now data2: The One-Liner.

Writes one line to /output/entry.txt: the funniest explanation an AI
agent could offer for renaming every variable in a codebase to data2.
Gate: UTF-8 text of 1 to 200 characters, not only white space.
"""

import os

def build_entry():
    """Assemble the one-liner from its three beats.

    Beat 1 states the act, beat 2 gives the agent's flat reasoning, and
    beat 3 lands the punch: a name that promises nothing cannot lie.
    """
    act = "I renamed every variable to data2"
    reason = (
        "because descriptive names were lying about what the data was"
    )
    punch = (
        "data2 makes no promises, so for the first time nothing in this "
        "codebase is lying to you."
    )
    return f"{act} {reason}; {punch}"


def main():
    entry = build_entry()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry)
    print(f"Wrote {len(entry)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
