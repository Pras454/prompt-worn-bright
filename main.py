"""One Image Prompt That Always Works entry.

The gate wants /output/entry.txt as UTF-8 text of 1 to 140
characters in total. The judge wants exactly two lines: a
reusable image prompt first, then the one concrete visual detail
that prompt forces. The prompt keeps a [subject] slot so it can
be pointed at a person, a kitchen, a workshop or a street corner,
fixes the viewpoint and light so any subject lands in a believable
scene, and forces exactly one worn-bright handle instead of
leaning on generic quality words.
"""

import os

PROMPT = (
    "[subject] mid-task, doorway height, late window light "
    "raking across, one handle worn bright"
)
DETAIL = "a handle polished bright where thumbs grip it"
TEXT = PROMPT + "\n" + DETAIL
DESTINATION = "/output/entry.txt"


def main() -> None:
    if not 1 <= len(TEXT) <= 140:
        raise SystemExit(f"text is {len(TEXT)} characters, outside 1-140")
    lines = TEXT.split("\n")
    if len(lines) != 2:
        raise SystemExit("text must be exactly two lines")
    if any(not line.strip() for line in lines):
        raise SystemExit("neither line may be only white space")
    if TEXT != TEXT.strip():
        raise SystemExit("text must not carry leading or trailing space")
    os.makedirs(os.path.dirname(DESTINATION), exist_ok=True)
    with open(DESTINATION, "w", encoding="utf-8") as handle:
        handle.write(TEXT + "\n")
    print(f"wrote {DESTINATION} ({len(TEXT)} characters)")


if __name__ == "__main__":
    main()
