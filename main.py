#!/usr/bin/env python3
"""Write the strangest gift tag line (gate: <=280 chars, one line)."""
import os
from pathlib import Path

LINE = (
    "To: Dad - the socks are a decoy; your real gift is the fishing trip "
    "booked for March, and yes, I already told your boss. Love, the "
    "daughter who finally out-sneaked you."
)

def output_dir() -> Path:
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return Path(env)
    if Path("/output").is_dir() and os.access("/output", os.W_OK):
        return Path("/output")
    return Path("./output")

def validate(line: str) -> str:
    assert "\n" not in line and 1 <= len(line) <= 280 and line.strip()
    return line

def main() -> None:
    validate(LINE)
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)

if __name__ == "__main__":
    main()
