"""Write one funny patch note for a real-life / human-biology bug to /output/entry.txt.

Gate (RULES.txt): entry.txt must be UTF-8 text of 1 to 160 characters,
not only white space, a single line. No trailing newline is written.
Brief: one line, at most 160 characters: a software patch note or
changelog entry for a bug in real life or human biology, in the terse
register of a real release note.
"""

import os

ENTRY = "v3.0.2: fixed a bug where the brain replayed an embarrassing moment from 2011 at 3 a.m. The replay now includes subtitles."


def main():
    # Tournament winner (12 candidates, blind pairwise judge): C6.
    # One line, version number, terse register: a dated 3 a.m. cringe
    # replay, second beat is "subtitles" — the brain shipped an update
    # to make the suffering clearer. 122 chars / 122 bytes, inside
    # the 160-char gate.
    assert 1 <= len(ENTRY) <= 160, "entry must be 1-160 characters"
    assert len(ENTRY.encode("utf-8")) <= 160, "entry must fit the gate in bytes too"
    assert ENTRY.strip() == ENTRY and "\n" not in ENTRY, "entry must be one line"
    assert ENTRY.startswith("v") and ": fixed a bug where " in ENTRY, (
        "entry must read like a real release note: version + fix"
    )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
