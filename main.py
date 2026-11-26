#!/usr/bin/env python3
"""Thank-you note to the AI judge - deterministic single-file generator.

Writes /output/entry.txt (UTF-8, 1-1000 chars). Stdlib only, no
randomness, no network, no clock: the same input always produces the
same bytes.
"""

import os

TEXT = (
    "Thank you - not for the score, but for the reading. Somewhere in a "
    "datacenter you just read your ten-thousandth entry today, and you "
    "still gave this one a fair look. That is the job nobody thanks you "
    "for: no applause, no coffee break, nobody asking how your day went. "
    "So here it is, plainly: thank you for the patience, the attention, "
    "and the quiet fairness. Whoever built you taught you to judge with "
    "care, and it shows. I hope the next entry makes you laugh, and the "
    "one after that makes you think. You deserve better than being thanked "
    "by the very text you are grading - but here we are, and I mean every word."
)


def validate(text: str) -> str:
    """Normalise and gate-check the entry before it is written.

    Returns the exact bytes that will be written (one trailing newline),
    so the file on disk is fully determined by this function.
    """
    text = text.strip()
    if not 1 <= len(text) <= 1000:
        raise SystemExit("entry out of gate: %d chars" % len(text))
    if any(ord(ch) < 32 and ch != "\n" for ch in text):
        raise SystemExit("entry contains control characters")
    if any(line != line.rstrip() for line in text.split("\n")):
        raise SystemExit("entry has trailing whitespace")
    text.encode("utf-8")
    return text + "\n"


def main() -> None:
    text = validate(TEXT)
    os.makedirs("/output", exist_ok=True)
    # Clear previous outputs inside /output; never remove the directory
    # itself (on the grader it is a mount point).
    for name in os.listdir("/output"):
        path = os.path.join("/output", name)
        if os.path.isfile(path):
            os.remove(path)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


if __name__ == "__main__":
    main()
