"""Write the one-line grilled cheese recipe to the output folder."""

import os
import pathlib
import re

LINE = (
    "Spread 1 tbsp butter outside 2 sourdough slices, press on 1 tbsp grated Parmesan, "
    "fill with 80 g grated cheddar, pan-fry covered on low 4 min, then flip and fry "
    "uncovered 4 min until crisp and molten."
)
LIMIT = 200

# What the judge's brief asks a complete recipe to say, and how this line says it,
# in the order in which the cook meets it.
ELEMENTS = {
    "the fat on the outside": r"^Spread \d+ tbsp butter outside\b",
    "the bread and how many slices": r"\b2 sourdough slices\b",
    "the cheese on the crust": r"\bpress on \d+ tbsp grated Parmesan\b",
    "the cheese inside with its amount": r"\bfill with \d+ g grated cheddar\b",
    "the pan, the lid, a low heat and the minutes": r"\bpan-fry covered on low \d+ min\b",
    "the flip and the minutes without the lid": r"\bflip and fry uncovered \d+ min\b",
    "when it is done": r"\buntil crisp and molten\.$",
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
    found = {name: re.search(pattern, line) for name, pattern in ELEMENTS.items()}
    missing = [name for name, match in found.items() if not match]
    if missing:
        return "the recipe does not say: " + ", ".join(missing)
    places = [match.start() for match in found.values()]
    if places != sorted(places):
        return "the steps are not in cooking order"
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
