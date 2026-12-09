"""Final_FINAL_v9 — the funniest excuse for missing a deadline.

The file was done; committing to that filename was the hard part.
Writes the single entry line to entry.txt in MAKEFUN_OUTPUT_DIR.
"""
import os
from pathlib import Path

ENTRY = "I missed the deadline because the file was finished, but naming it final_FINAL_v9 felt like a commitment I wasn't ready for."


def main() -> None:
    # No trailing newline: entry.txt must be exactly the one line (<=140 chars).
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
