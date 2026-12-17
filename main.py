# SPDX-License-Identifier: MIT
"""Write one line: the worst advice ever actually followed."""

import os
from pathlib import Path

LINE = (
    "'Never test the brakes, it wears them out.' "
    "I saved mine for 3 years, then spent $4,800 meeting a tree at 40 mph."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
