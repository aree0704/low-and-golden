"""Write the one-line grilled cheese recipe to the output folder."""

import os
import pathlib

LINE = (
    "Fill 2 sourdough slices with 50 g cheddar and 30 g Gruyère, grated, spread 1 tbsp butter "
    "outside, pan-fry on low 5 min a side until golden and melted, then rub the hot crust "
    "with a cut garlic clove."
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
    if not line.endswith(".") or ". " in line:
        return "the line must be one sentence"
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
