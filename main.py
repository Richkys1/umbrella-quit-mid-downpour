# SPDX-License-Identifier: MIT
"""One-line excuse, in the umbrella's own voice."""

import os
from pathlib import Path

LINE = (
    "I didn't vanish, I quit mid-downpour \u2014 you only remember me when "
    "you're soaked, you choke me by the handle, and last Tuesday you used "
    "my metal tip to fish your keys out of a drain."
)


def write_entry() -> Path:
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    return target


if __name__ == "__main__":
    assert 1 <= len(LINE) <= 280 and "\n" not in LINE
    print(write_entry())
