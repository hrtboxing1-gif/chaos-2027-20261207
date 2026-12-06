#!/usr/bin/env python3
"""make.fun entry: "The 2027 Chaos Forecast Open"
(u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b).

Writes one forecast line to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt). Python 3, standard library only.
No network. The line is at most 140 characters per the bounty gate.
The forecast: by March 2027 eggs are locked behind glass and a
neighbour pays for a bag of rice with a bicycle.
"""
import os
from pathlib import Path

ENTRY = "By March 2027 the grocery store locks the eggs behind glass, and your neighbour trades a bicycle for a bag of rice."

# The sealed gate rejects an entry that is empty or over 140 chars,
# so refuse to write one instead of shipping a bad file.
if not ENTRY or len(ENTRY) > 140:
    raise SystemExit(f"entry is {len(ENTRY)} chars; limit is 140")

# The forecast must name 2027 and pin a month to it, and it must be a
# single sentence: one full stop, at the very end.
months = ("January", "February", "March", "April", "May", "June", "July",
          "August", "September", "October", "November", "December")
if "2027" not in ENTRY or not any(m in ENTRY for m in months):
    raise SystemExit("entry must name 2027 and a month")
if ENTRY.count(".") != 1 or not ENTRY.endswith("."):
    raise SystemExit("entry must be exactly one sentence")

out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out_dir.mkdir(parents=True, exist_ok=True)
out_path = out_dir / "entry.txt"
out_path.write_text(ENTRY, encoding="utf-8")

# Self-check: the bytes just written must match the entry.txt shipped in
# this repository, so the program and the recorded entry can never drift.
recorded = Path(__file__).with_name("entry.txt").read_text(encoding="utf-8")
if recorded != ENTRY:
    raise SystemExit("entry.txt in repo does not match ENTRY")
print(f"Wrote {len(ENTRY)} chars to {out_path}")
