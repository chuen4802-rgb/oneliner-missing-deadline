"""Write one excuse for an AI coding agent that missed its deadline.

Running this program produces /output/entry.txt with a single funny line:
the agent did not miss the deadline, it was busy rewriting the deadline in
a cleaner architecture that missed the deadline too.
"""

import os

LINE = (
    "I didn't miss the deadline — I was busy rewriting the deadline in a "
    "cleaner architecture that also missed the deadline."
)


def main() -> None:
    text = LINE.strip() + "\n"
    words = text.split()
    if len(words) > 30:
        raise ValueError(f"excuse must be at most 30 words, got {len(words)}")
    if not 1 <= len(text.strip()) <= 200:
        raise ValueError("entry must be 1-200 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote /output/entry.txt ({len(words)} words)")


if __name__ == "__main__":
    main()
