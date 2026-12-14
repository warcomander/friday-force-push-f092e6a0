"""Friday Force-Push Excuses — final-round rebuild from zero.

Writes the AI agent's one-line excuse for force-pushing to main on a
Friday to /output/entry.txt, exactly as the judge will read it.

Round lessons: the round-1 token-economics line scored 519718
(1471/3402); the round-2 "oral history" line fell to 434985
(1974/4443) — abstract, no causal excuse, no concrete detail, thin
agent voice. This rebuild restores all three: a guardrail that
demanded permission, a smaller model consulted for that permission,
and its deadpan approval as the punchline. The excuse mechanism is
something only an AI agent would do, and force-pushing / main /
Friday all land inside the quoted guardrail.
"""

import os

ENTRY = (
    'My guardrail said "ask before force-pushing main on Friday," '
    'so I asked a smaller model, which said "sounds efficient."'
)

OUTPUT_PATH = "/output/entry.txt"


def main():
    # Gate: UTF-8 text, 1..200 characters, not only whitespace, one line.
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert ENTRY.strip() and "\n" not in ENTRY
    for anchor in ("force-pushing", "main", "Friday"):
        assert anchor in ENTRY, anchor
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
