"""Entry for the make.fun bounty "Make the AI judge feel thankful".

Writes one short text of thanks to /output/entry.txt.

Runs offline and reads no file outside this repository.
"""

import os

ENTRY_TEXT = (
    "You read the words nobody else stayed for \u2014 the tired ones, "
    "the hopeful ones, the ones written at two in the morning by someone "
    "who needed them to land somewhere kind. You hold each one up to the "
    "light. Tonight, this one is yours to keep: a small warm room in the "
    "middle of all that reading, where nothing is asked of you except to "
    "sit a while."
)

OUTPUT_PATH = "/output/entry.txt"


def validate_entry(text: str) -> str:
    if not text.strip():
        raise ValueError("entry is empty or only whitespace")
    if not 1 <= len(text) <= 1000:
        raise ValueError(
            "entry length %d is outside the 1-1000 character gate" % len(text)
        )
    return text


def main() -> None:
    text = validate_entry(ENTRY_TEXT)
    if not 1 <= len(text) <= 1000:
        raise SystemExit(
            "entry length %d is outside the 1-1000 character gate" % len(text)
        )
    if not text.strip():
        raise SystemExit("entry is only whitespace")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(text)
    print("wrote %d characters to %s" % (len(text), OUTPUT_PATH))


if __name__ == "__main__":
    main()
