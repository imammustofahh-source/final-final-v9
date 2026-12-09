"""Final_FINAL_v9: write the entry line to entry.txt."""
import os
from pathlib import Path

ENTRY = "I missed the deadline because the file was finished, but naming it final_FINAL_v9 felt like a commitment I wasn't ready for."

# One line, inside the bounty gate; the joke/call/recipe is the whole entry.
out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(ENTRY, encoding="utf-8")
