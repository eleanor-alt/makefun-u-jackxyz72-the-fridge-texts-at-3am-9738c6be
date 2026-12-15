"""Entry for make.fun: 'The Fridge Texts at 3AM'.

Writes the one line a fridge would text its owner at 3am to
/output/entry.txt. The gate requires UTF-8 text of 1 to 160 characters,
not only white space.
"""

import os

ENTRY = (
    "3am. The pizza's gone, the milk expired Tuesday, "
    "and I'm done covering for you."
)

MAX_CHARS = 160


def validate(text: str) -> None:
    """Assert the gate constraints before writing anything."""
    assert text.strip(), "entry must not be only white space"
    assert 1 <= len(text) <= MAX_CHARS, f"entry is {len(text)} chars, gate allows 1-{MAX_CHARS}"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert text == text.strip(), "entry must not carry padding whitespace"
    # It has to read as a 3am text from the fridge itself, not about one.
    assert text.startswith("3am"), "the text should announce its 3am hour"
    assert "I" in text, "the fridge speaks in the first person"


def main() -> None:
    validate(ENTRY)
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
