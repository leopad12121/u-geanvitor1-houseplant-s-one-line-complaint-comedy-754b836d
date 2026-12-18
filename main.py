"""Write the houseplant's complaint to entry.txt.

The plant has gone a week without water and is lodging
a formal objection. The text never changes between runs.
"""

import os

# Day count first, so the neglect is established before
# the cactus comparison delivers the punchline.
NEGLECT = "Day 7 without water. "
CONTRAST = "The cactus is fine. I am not the cactus. "
VERDICT = "That was the whole arrangement."
ENTRY_TEXT = NEGLECT + CONTRAST + VERDICT  # 93 chars, cap 160


def target_folder():
    """The folder the runner designated for outputs."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    folder = target_folder()
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY_TEXT)
    # Confirm what landed on disk matches the intended
    # line exactly; the character cap leaves no slack.
    with open(path, encoding="utf-8") as handle:
        saved = handle.read()
    assert saved == ENTRY_TEXT, "entry.txt does not match ENTRY_TEXT"
    print(f"entry.txt: {len(saved)} characters written")


if __name__ == "__main__":
    main()
