"""Empty Mug, 3 PM: The Refill Text.

Entry for make.fun's "Empty Mug, 3 PM: The Refill Text" bounty.
The program writes one text message to /output/entry.txt: the empty
desk mug, at 3 PM, warning its owner that the free trial of a working
brain expires at 3:15 and can be renewed with a single coffee --
no card required, just a short walk to the kitchen.
"""

from pathlib import Path

# The mug's text. Kept under the 159-character gate with room to spare;
# the joke is one beat: afternoon alertness as an expiring free trial.
TEXT = (
    "3 PM. Your free trial of a working brain expires at 3:15. "
    "Renew with one coffee: no card required, just a short walk to the kitchen."
)

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARACTERS = 159


def check_gate(text: str) -> None:
    """Mirror the competition gate: UTF-8 text, 1..159 chars, not blank."""
    if not text.strip():
        raise ValueError("entry text is blank")
    if len(text) > MAX_CHARACTERS:
        raise ValueError(f"entry text is {len(text)} characters, over the gate")
    text.encode("utf-8")  # raises if not encodable


def main() -> None:
    check_gate(TEXT)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(TEXT, encoding="utf-8")
    print(TEXT)
    print(f"({len(TEXT)} characters, written to {OUTPUT_PATH})")


if __name__ == "__main__":
    main()
