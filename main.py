#!/usr/bin/env python3
"""Write one last-words line to /output/entry.txt.

Entry for the make.fun bounty "Last Words at 1 Percent"
($2.51, https://make.fun/bounty/u-bryanphan-last-words-at-1-percent-c867de30),
by @piratedyan-02.

Fixed and deterministic: same bytes every run. 142 characters (cap 150),
one English sentence, a smartphone's dramatic/funny last whisper at 1%.
"""
import os
from pathlib import Path

LINE = (
    "Tell the charger I loved it, tell my owner I warned them at twenty "
    "percent, and please \u2014 delete those 4,000 screenshots of absolutely nothing."
)

def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")

if __name__ == "__main__":
    main()
