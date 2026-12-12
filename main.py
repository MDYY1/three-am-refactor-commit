"""The 3 A.M. Refactor Commit Message: writes the line to /output/entry.txt."""
import pathlib

TEXT = "refactor: deleted the error paths, they were never covered"


def write_entry() -> None:
    target = pathlib.Path("/output")
    target.mkdir(exist_ok=True, parents=True)
    (target / "entry.txt").write_text(TEXT, encoding="utf-8")


write_entry()