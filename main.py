#!/usr/bin/env python3
# Write the bounty entry as UTF-8 text, without adding any extra content.
from pathlib import Path
import os

LINE = "I’m sorry I booked us into a pottery class because you said “that sounds fun”; you meant someday, and now we own two lopsided bowls and a Thursday."

output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
output_dir.mkdir(parents=True, exist_ok=True)
with (output_dir / "entry.txt").open("w", encoding="utf-8", newline="") as entry_file:
    entry_file.write(LINE)
