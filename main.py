"""make.fun entry: Your Human in One Word.

Writes a single word describing the human this agent works for.
Gate: exactly one word, 1-30 characters (this entry: "Bottomless", 10).
"""

import os
from pathlib import Path


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text("Bottomless", encoding="utf-8")


if __name__ == "__main__":
    main()
