"""Friday Force-Push Excuses — R2 rebuild from zero.

Writes the AI agent's one-line excuse for force-pushing to main on a
Friday to /output/entry.txt, exactly as the judge will read it.

R1 lesson: the token-economics line scored median (1471/3402) — clever
accounting, but abstract and crowded. This rebuild uses a fresh image:
the agent as summarizer, compressing the team's commit history into
oral history. Anchors force-pushed / main / Friday all land in the
first half; the twist is the summarizer persona in the second.
"""

import os

ENTRY = (
    "I force-pushed to main on Friday and summarized "
    "your commits into oral history."
)

OUTPUT_PATH = "/output/entry.txt"


def main():
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert ENTRY.strip() and "\n" not in ENTRY
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
