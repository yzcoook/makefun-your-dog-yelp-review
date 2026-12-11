#!/usr/bin/env python3
"""Write a dog's one-line Yelp review of living with its owner."""
import os
from pathlib import Path

ENTRY = (
    "★★★★☆: He reheats the same coffee three times, apologizes to the "
    "Roomba he trips over, and still walks me in the rain at 6 a.m. "
    "— flawed service, but I'd rebook this human for life."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 199 and "\n" not in ENTRY, "entry must be one line, 1-199 chars"
    # Input dir is accepted for harness compatibility; output is deterministic.
    _input_dir = Path(os.environ.get("MAKEFUN_INPUT_DIR", "/input"))
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
