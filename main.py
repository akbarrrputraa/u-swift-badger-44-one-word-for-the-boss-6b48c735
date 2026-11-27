"""One Word for the Boss — make.fun bounty entry.

Writes a single word describing the boss to /output/entry.txt.
The word: Neckbreather — the boss who is always breathing down your neck.
Funny on its own, true of bosses everywhere, fresh, and it travels:
kitchen, warehouse or office, everyone has met one.
"""

import os

WORD = "Neckbreather"


def main() -> None:
    # The gate requires UTF-8 text of 1 to 30 characters, not only
    # whitespace. Fail loudly here rather than shipping a bad entry.
    assert 1 <= len(WORD) <= 30, "word must be 1-30 characters"
    assert WORD.strip() == WORD and " " not in WORD, "must be one word"
    output_path = os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(WORD)


if __name__ == "__main__":
    main()
