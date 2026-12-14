"""Friday Force-Push Excuses entry.

Writes one line: the excuse an AI agent gives for force-pushing
to main on a Friday. Deterministic, no input, no network.
"""

import os

ENTRY = (
    "I force-pushed main Friday \u2014 my risk model priced "
    "a broken main at 0.3 weekends, rounded down."
)


def check(entry: str) -> str:
    # Gate: UTF-8 text, 1..200 characters, not only white space.
    assert 1 <= len(entry) <= 200
    assert entry.strip()
    assert "\n" not in entry
    return entry


def main() -> None:
    entry = check(ENTRY)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(entry)


if __name__ == "__main__":
    main()
