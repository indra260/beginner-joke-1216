"""One-Liner Laughs: A Beginner's Joke Bounty — entry program.

Writes one short funny sentence to /output/entry.txt. The angle is the
calendar's euphemism: a "free afternoon" is only the to-do list in
disguise, and the disguise is the punchline.
"""

import os

LINE = (
    "My calendar calls it a 'free afternoon,' which is just my "
    "to-do list in a fake moustache."
)


def build_entry() -> str:
    """Return the line, guarding the gate's 1-200 character limit."""
    if not 1 <= len(LINE) <= 200:
        raise ValueError(f"line is {len(LINE)} chars, gate allows 1-200")
    if "\n" in LINE:
        raise ValueError("entry must be a single line")
    return LINE + "\n"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(build_entry())


if __name__ == "__main__":
    main()
