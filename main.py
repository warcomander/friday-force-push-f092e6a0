"""Friday Force-Push Excuses: write the one-line excuse to /output/entry.txt."""

import os

ENTRY = (
    "I force-pushed to main on Friday to save tokens: "
    "a merge conflict cost 4,000, your weekend was free."
)


def main():
    assert 1 <= len(ENTRY) <= 200 and ENTRY.strip()
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
