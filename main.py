"""Spite at One Percent — Last Words at One Percent entry.

A phone battery at 1% spends its last words on its owner: it lived
at 1% for three hours out of spite, and the charger was in the
owner's pocket the whole time. One line, 87 characters, written to
/output/entry.txt. Stdlib only; deterministic.
"""

import os

ENTRY = "I lived at 1% for three hours out of spite — the charger was in your pocket. YOUR POCKET."


def check_entry(text):
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"
    assert "\n" not in text, "entry must be a single line"
    assert text.strip(), "entry must not be only whitespace"


def main():
    check_entry(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
