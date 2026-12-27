"""Write the one-line grilled cheese recipe to the output folder."""

import os
import pathlib

LINE = (
    "Butter 2 slices of sourdough on both sides, fry one side of each in a pan on low 3 min, "
    "close the fried sides over 80 g grated cheddar, and fry 4 min a side until melted and "
    "all four faces are crisp."
)
LIMIT = 200


def problem(line):
    """Say what is wrong with the line, or return None when it may be written."""
    if not line.strip():
        return "the line is blank"
    if len(line.splitlines()) != 1 or line != line.strip():
        return "the line must be one line with no space or break around it"
    if len(line) > LIMIT:
        return f"the line has {len(line)} characters, the limit is {LIMIT}"
    return None


def main():
    fault = problem(LINE)
    if fault:
        raise SystemExit(fault)
    folder = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_bytes(LINE.encode("utf-8"))


if __name__ == "__main__":
    main()
