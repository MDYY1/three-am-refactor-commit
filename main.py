#!/usr/bin/env python3
"""The 3 A.M. Refactor Commit Message: writes /output/entry.txt."""
from pathlib import Path

LINE = "refactor: deleted the error paths, they were never covered"


def main() -> None:
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()