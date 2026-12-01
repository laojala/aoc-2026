#!/usr/bin/env python3

import argparse
from pathlib import Path


parser = argparse.ArgumentParser(description="Create a new Advent of Code day.")
parser.add_argument("day", type=int, choices=range(1, 26))
args = parser.parse_args()

folder = Path(__file__).resolve().parent.parent / f"day{args.day}"
try:
    folder.mkdir()
except FileExistsError:
    parser.exit(1, f"Already exists: {folder}\n")

(folder / "main.py").write_text(
    '''from pathlib import Path

from helpers.read_input import InputReader

folder = Path(__file__).parent
reader = InputReader(folder / "example.data")
#reader = InputReader(folder / "input.data")
data = reader.lines()



# assert(part1 == 0)
# assert(part2 == 0)

''',
    encoding="utf-8",
)
for filename in ("input.data", "example.data"):
    (folder / filename).touch(exist_ok=False)

print(f"Created {folder.name}")
print(f"Run from {folder.parent}: mise run day {args.day}")
