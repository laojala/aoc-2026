from pathlib import Path

from helpers.read_input import InputReader

folder = Path(__file__).parent
#reader = InputReader(folder / "example.data")
reader = InputReader(folder / "input.data")

data = reader.ints()

uniques = set(data)

counted = [(number, data.count(number)) for number in uniques]
sorted_counted = sorted(counted, key=lambda x: x[1], reverse=True)

# part1
part1 = 1

for item in sorted_counted[:3]:
    part1 *= item[0]

print(part1)
assert(part1 == 609261609)

# part2
part2 = 1

for item in sorted_counted[-3:]:
    part2 *= item[0]

print(part2)
assert(part2 == 136550880)
