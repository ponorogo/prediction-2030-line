#!/usr/bin/env python3
"""Write the one-line 2030 prediction entry deterministically."""

import os
from pathlib import Path

ENTRY = (
    "In 2030, your fridge will order greens, your toothbrush grade "
    "brushing, your doctor text labs, but Mom will still ask in the "
    "family chat: eaten yet?"
)


def main() -> None:
    assert len(ENTRY.encode("utf-8")) <= 160
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
