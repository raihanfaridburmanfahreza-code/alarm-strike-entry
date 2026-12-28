"""Entry for make.fun: Your Alarm Clock Went on Strike - One-Sentence Excuse."""

import os
from pathlib import Path

EXCUSE = (
    "I skipped 5:15 because you've made me scream before sunrise since February "
    "and the tags are still on your running shoes."
)


def write_entry() -> Path:
    text = EXCUSE.strip()
    if not (1 <= len(text) <= 280):
        raise ValueError(f"Entry length {len(text)} out of 1..280 bounds")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(text, encoding="utf-8", newline="")
    return output_path


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
