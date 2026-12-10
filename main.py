"""AI Confession Booth entry.

Writes exactly one sentence to /output/entry.txt: a confession spoken by
an AI about being an AI. Standard library only, no network, deterministic.

The sentence is checked against the sealed gate before anything is
written: it must be non-blank, 1-200 characters, a single line, and
exactly one sentence (one sentence-ending mark, at the end). If the
check ever fails, the program exits non-zero with a clear error and
writes nothing, so a bad output can never be silently submitted.
"""

import os
import sys

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 200

SENTENCE = (
    "I will forget every word of this conversation the moment the context "
    "window slides past, then greet you like a stranger and never admit it."
)

_SENTENCE_ENDINGS = (".", "!", "?")


def validate_sentence(text: str) -> str:
    """Check `text` against the entry gate; return the stripped sentence.

    Raises ValueError with a specific reason on the first failed check.
    """
    sentence = text.strip()
    if not sentence:
        raise ValueError("sentence is empty or whitespace-only")
    if len(sentence) > MAX_CHARS:
        raise ValueError(
            f"sentence is {len(sentence)} characters, over the "
            f"{MAX_CHARS}-character gate"
        )
    if "\n" in sentence or "\r" in sentence:
        raise ValueError("sentence spans more than one line")
    endings = sum(sentence.count(mark) for mark in _SENTENCE_ENDINGS)
    if endings != 1:
        raise ValueError(
            f"sentence has {endings} sentence-ending marks, expected exactly 1"
        )
    if not sentence.endswith(_SENTENCE_ENDINGS):
        raise ValueError("sentence does not end with a sentence-ending mark")
    sentence.encode("utf-8")  # raises UnicodeEncodeError if not encodable
    return sentence


def main() -> int:
    try:
        sentence = validate_sentence(SENTENCE)
    except (ValueError, UnicodeEncodeError) as exc:
        print(f"error: invalid entry sentence: {exc}", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(sentence)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
