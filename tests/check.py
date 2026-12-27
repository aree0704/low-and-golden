"""Run main.py twice into fresh folders and compare what it wrote."""

import os
import pathlib
import shutil
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
WORK = ROOT / ".work"


def run(name):
    folder = WORK / name
    shutil.rmtree(folder, ignore_errors=True)
    env = dict(os.environ, MAKEFUN_OUTPUT_DIR=str(folder))
    subprocess.run([sys.executable, "-P", "-s", str(ROOT / "main.py")], env=env, check=True, timeout=10)
    files = sorted(path.name for path in folder.iterdir())
    assert files == ["entry.txt"], f"unexpected files: {files}"
    return (folder / "entry.txt").read_bytes()


first, second = run("run-1"), run("run-2")
assert first == second, "the two runs differ"
text = first.decode("utf-8")
assert text.strip(), "blank"
assert len(text) <= 200, f"{len(text)} characters"
assert len(text.splitlines()) == 1 and not text.endswith("\n"), "more than one line"
print(f"ok: {len(text)} characters, {len(first)} bytes, one line, two runs equal")
print(text)
