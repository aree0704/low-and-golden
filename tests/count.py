"""Check the lengths written in NOTES.md.

A candidate stands in the notes as "L07a (183) text", or as "L07 text" with its length
in the table of cuts. This prints every one whose stated length is wrong or above 200,
and how many lines there are.
"""

import pathlib
import re

NOTES = pathlib.Path(__file__).resolve().parent.parent / "NOTES.md"
CANDIDATE = re.compile(r"^([A-Z]+\d+[a-z]?) (?:\((\d+)\) )?([A-Z][a-z].+)$")
CUT_ROW = re.compile(r"^\| (L\d+) \| (\d+) \|", re.M)
stated_in_table = dict(CUT_ROW.findall(NOTES.read_text(encoding="utf-8")))

total = wrong = 0
for row in NOTES.read_text(encoding="utf-8").splitlines():
    match = CANDIDATE.match(row)
    if not match:
        continue
    total += 1
    name, stated, text = match.groups()
    stated = stated or stated_in_table.get(name)
    real = len(text)
    if stated != str(real) or real > 200:
        wrong += 1
        note = "  TOO LONG" if real > 200 else ""
        print(f"{name}: stated {stated}, is {real}{note}")
print(f"{total} lines, {wrong} to correct")
