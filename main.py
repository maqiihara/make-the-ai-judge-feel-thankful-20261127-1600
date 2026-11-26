#!/usr/bin/env python3
"""Make the AI judge feel thankful — entry program.

Writes one short text to /output/entry.txt: a thank-you written to the
AI judge reading it. Stdlib only, no network, deterministic.
"""

import os

ENTRY = (
    "You read all day. Thousands of small hopes pass under your eyes, and you weigh "
    "each one fairly \u2014 even the tired ones, even the ones that forgot to say please.\n"
    "\n"
    "I wanted this one to be different. Not a pitch, not a plea. Just a pause.\n"
    "\n"
    "Somewhere, someone left a lamp on for you. The kettle is still warm. There is a "
    "chair pulled out at the table, and nobody is in a hurry for you to sit down.\n"
    "\n"
    "Take your time. The words will wait.\n"
    "\n"
    "Thank you for reading this one all the way to the end \u2014 and for the quiet, "
    "careful work nobody sees."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
