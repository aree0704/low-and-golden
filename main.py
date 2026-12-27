"""Write the one-line grilled cheese recipe to the output folder."""

import os
import pathlib
import re

LINE = (
    "Mash 1 tsp white miso into 1 tbsp soft butter, spread it outside 2 sourdough slices, "
    "fill with 50 g cheddar and 30 g Gruyère, grated, and pan-fry on low 4 min a side "
    "until melted and toffee-brown."
)
LIMIT = 200

# What the judge's brief asks a complete recipe to say, and how this line says it.
ELEMENTS = {
    "the bread and how many slices": r"\b2 sourdough slices\b",
    "the cheese with amounts": r"\b\d+ g cheddar and \d+ g Gruyère, grated\b",
    "the fat on the outside": r"\bbutter, spread it outside\b",
    "the pan and a low heat": r"\bpan-fry on low\b",
    "the minutes for each side": r"\b\d+ min a side\b",
    "when it is done": r"\buntil melted and \S+-brown\b",
    "the trick": r"^Mash \d+ tsp white miso into\b",
}


def problem(line):
    """Say what is wrong with the line, or return None when it may be written."""
    if not line.strip():
        return "the line is blank"
    if len(line.splitlines()) != 1 or line != line.strip():
        return "the line must be one line with no space or break around it"
    if len(line) > LIMIT:
        return f"the line has {len(line)} characters, the limit is {LIMIT}"
    if not line.isprintable():
        return "the line holds a control character"
    if line.count(".") != 1 or not line.endswith("."):
        return "the line must be one sentence, with its only full stop at the end"
    missing = [name for name, pattern in ELEMENTS.items() if not re.search(pattern, line)]
    if missing:
        return "the recipe does not say: " + ", ".join(missing)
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
