#!/usr/bin/env python3
"""Name the AI-Run Wi-Fi Network entry for make.fun.

Writes one line, 1-159 characters, to /output/entry.txt, where the
judge reads it. Pure stdlib, deterministic, no randomness, no network,
no clock, no input data. The same line is written on every run.
"""

import os
from pathlib import Path

# Reads as a real SSID at a glance. The turn is model 'confidence' against signal bars: the network is up and the agent running it has no idea what it is doing. AI-specific, no recycled Wi-Fi meme.
LINE = 'Four_Bars_And_Zero_Confidence'

# The sealed gate accepts 1 to 159 characters, not only white space;
# fail loudly here instead of writing a file the judge would list invalid.
assert 1 <= len(LINE) <= 159, f"line is {len(LINE)} chars, gate is 1-159"
assert "\n" not in LINE and LINE.strip(), "line must be a single line"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out = Path(out_dir) / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the gate counts the file's characters (1-159).
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
