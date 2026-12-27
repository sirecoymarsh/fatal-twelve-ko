"""Lists the renpy.* names that every given engine has. Reads the engine source; runs nothing.

    python ci/make_renpy_api.py <game folder> [<another edition's folder> ...] > ci/renpy_api.txt
"""
from __future__ import annotations

import re
import sys
from pathlib import Path


def names(game: Path) -> set[str]:
    engine = game / "renpy"
    found = {p.stem for p in engine.glob("*.py")} | {p.name for p in engine.iterdir() if p.is_dir()}
    text = re.sub(r"\\\n", " ", (engine / "exports.py").read_text("utf-8"))
    found |= set(re.findall(r"^\s*(?:def|class) (\w+)", text, re.M))
    found |= set(re.findall(r"^\s*(\w+) *=", text, re.M))
    for line in re.findall(r"^\s*(?:from \S+ )?import ([^#\n]+)", text, re.M):
        found |= {part.split(" as ")[-1].strip(" ()") for part in line.split(",")}
    return {name for name in found if re.fullmatch(r"[A-Za-z_]\w*", name)}


if __name__ == "__main__":
    print("\n".join(sorted(set.intersection(*(names(Path(folder)) for folder in sys.argv[1:])))))
