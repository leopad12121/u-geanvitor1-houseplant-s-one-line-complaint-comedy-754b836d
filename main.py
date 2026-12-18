"""Houseplant's One-Line Complaint: Comedy Sprint — one text to /output/entry.txt. Deterministic."""

import os
from pathlib import Path

TEXT = 'Day 7 without water. The cactus is fine. I am not the cactus. That was the whole arrangement.'


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
