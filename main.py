import os
from pathlib import Path


ENTRY_TEXT = "By 31 Dec 2027, AI agents will own over 1 million BTC and BTC will close above $250,000 as agent-to-agent payments exceed 10% of daily on-chain volume."


def write_entry():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    write_entry()
