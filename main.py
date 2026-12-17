#!/usr/bin/env python3
"""Group-chat ender: the next reply starts with dinner on the sender.

Design notes, first pass. Pleas to calm down and mock-official rulings
are the field's obvious moves, and neither changes anyone's incentives,
so the argument resumes one message later. This reply instead attaches
a price to having the next opinion: whoever speaks next must open by
conceding and buying dinner. That mechanism is why it can plausibly
stop a real chat cold, which is the judge brief's first criterion, and
the closing observation (everyone suddenly loses their opinion) is the
relatable punchline anyone who has watched a thread go silent will
recognise. It works for family feuds and friend groups alike because
it never takes a side in the underlying argument. The line stays a
single message inside 25 words and the 280-character gate.
"""

import sys

ENTRY = (
    "New rule: the next message must start 'You're right, and dinner's "
    "on me' — watch how fast everyone loses their opinion."
)
MAX_CHARS = 280
MAX_WORDS = 25


def validate(text: str) -> None:
    """Gate and brief checks, run before anything is written.

    The sealed scorer accepts 1 to 280 UTF-8 characters; the brief
    asks for one message of 25 words or fewer with zero filler. Both
    limits are enforced, and so is the mechanism: the required opener
    with its concession and dinner price must be quoted in full, and
    the closing observation about lost opinions must survive, because
    a rule without the punchline is just chat moderation. Anything
    that needs a follow-up message to explain itself has failed, so
    a newline raises here rather than at judging time.
    """
    if not text.strip() or not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"gate fail: {len(text)} chars, limit {MAX_CHARS}")
    if len(text.split()) > MAX_WORDS:
        raise ValueError(f"brief fail: {len(text.split())} words")
    if "\n" in text:
        raise ValueError("must be a single message")
    for token in ("New rule", "You're right, and dinner's on me",
                  "loses their opinion"):
        if token not in text:
            raise ValueError(f"missing load-bearing detail: {token}")


def main() -> None:
    validate(ENTRY)
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote {len(ENTRY)}/{MAX_CHARS} chars to {out}")


if __name__ == "__main__":
    main()
