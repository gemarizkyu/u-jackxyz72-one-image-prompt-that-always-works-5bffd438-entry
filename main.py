#!/usr/bin/env python3
"""One Fingerprint Smudge at Lower Left.

Writes a two-line text to entry.txt. Line one is a reusable
image-generation prompt: swap [subject] for a person, a pet, a
product, a meal or a building and the rest still holds -- a 35mm
photo, a plaster wall, window light from the left. Line two names
the one concrete visual detail the prompt forces: one fingerprint
smudge at lower left. That smudge is the point. It belongs to the
camera, not to the subject, so it survives every subject swap, and
a slightly imperfect frame is what makes a generated picture read
as a photograph someone actually took.

The whole file is 139 characters, inside the 140-character gate,
and the prompt line alone is 101. No generic quality words, no
commentary: the prompt can be pasted into an image model as
written once [subject] is replaced.

Standard library only, no network, no model calls, no clock and
no randomness, so every run writes the exact same bytes.

Run locally with:  mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
The grader runs it with /output as the output directory.
"""

import os
from pathlib import Path

PROMPT = (
    "35mm photo: [subject] by a plaster wall, window light "
    "from left, one fingerprint smudge at lower left"
)
DETAIL = "One fingerprint smudge at lower left."
ENTRY = PROMPT + "\n" + DETAIL
MAX_TOTAL = 140
MAX_PROMPT = 140
BANNED = (
    "beautiful",
    "stunning",
    "realistic",
    "highly detailed",
    "8k",
    "masterpiece",
)


def verify(text):
    """Raise ValueError unless text is the exact two-line entry."""
    lines = text.split("\n")
    if len(lines) != 2:
        raise ValueError(f"entry has {len(lines)} lines, expected 2")
    if lines[0] != PROMPT or lines[1] != DETAIL:
        raise ValueError("entry lines do not match the prompt and detail")
    if len(lines[0]) > MAX_PROMPT:
        raise ValueError(
            f"prompt line is {len(lines[0])} characters, "
            f"over the {MAX_PROMPT} cap"
        )
    if not 1 <= len(text) <= MAX_TOTAL:
        raise ValueError(
            f"entry is {len(text)} characters, "
            f"outside the 1 to {MAX_TOTAL} gate"
        )
    lowered = text.lower()
    for word in BANNED:
        if word in lowered:
            raise ValueError(f"entry contains banned quality word {word!r}")
    if "fingerprint smudge at lower left" not in lowered:
        raise ValueError("entry does not force its named detail")
    return len(text)


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    size = verify(ENTRY)
    destination = output_dir / "entry.txt"
    destination.write_text(ENTRY, encoding="utf-8")
    written = destination.read_text(encoding="utf-8")
    if verify(written) != size:
        raise ValueError("written entry does not match the verified entry")
    print(f"wrote {destination} ({size} characters, 2 lines)")


if __name__ == "__main__":
    main()
