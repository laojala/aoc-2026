"""Read input files. Relative filenames use the working directory."""

from pathlib import Path


class InputReader:
    def __init__(self, filename: str | Path) -> None:
        self.path = Path(filename)

    def text(self) -> str:
        # abc
        # def
        # ghi
        # Returns: "abc\ndef\nghi\n" (whitespace preserved)
        return self.path.read_text(encoding="utf-8")

    def lines(self) -> list[str]:
        # abc
        #
        # def
        # Returns: ["abc", "", "def"] (spaces preserved)
        return self.text().splitlines()

    def ints(self) -> list[int]:
        # 123
        # -45
        # 67
        # Returns: [123, -45, 67]
        return [int(line) for line in self.lines()]

    def csv_ints(self) -> list[int]:
        # 3,4,3
        # 1,2
        # 5,6
        # Returns: [3, 4, 3, 1, 2, 5, 6] (rows combined)
        return [int(number) for line in self.lines() for number in line.split(",")]

    def words(self) -> list[list[str]]:
        # noop
        # addx -3
        # addx 5
        # Returns: [["noop"], ["addx", "-3"], ["addx", "5"]]
        return [line.split() for line in self.lines()]

    def groups(self) -> list[list[str]]:
        # abc
        #
        # def
        # Returns: [["abc"], ["def"]] (empty lines separate nonempty groups)
        groups: list[list[str]] = []
        group: list[str] = []
        for line in self.lines():
            if line:
                group.append(line)
            elif group:
                groups.append(group)
                group = []
        if group:
            groups.append(group)
        return groups

    def split_lines(self, separator: str) -> list[list[str]]:
        # 6,10
        # 0,14
        # 9,10
        # Returns with separator=",": [["6", "10"], ["0", "14"], ["9", "10"]]
        return [line.split(separator) for line in self.lines()]

    def str_int_pairs(self) -> list[tuple[str, int]]:
        # forward 5
        # down 5
        # up 3
        # Returns: [("forward", 5), ("down", 5), ("up", 3)]
        return [(word, int(number)) for word, number in (line.split() for line in self.lines())]

    def digit_grid(self) -> list[list[int]]:
        # 123
        # 456
        # 789
        # Returns: [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
        return [[int(digit) for digit in line] for line in self.lines()]

    def int_grid(self) -> list[list[int]]:
        # 12 -3 4
        # 5 60 7
        # 8 9 10
        # Returns: [[12, -3, 4], [5, 60, 7], [8, 9, 10]]
        return [[int(number) for number in line.split()] for line in self.lines()]

    def str_grid(self) -> list[list[str]]:
        # .#.
        # ##.
        # ..#
        # Returns: [[".", "#", "."], ["#", "#", "."], [".", ".", "#"]]
        return [list(line) for line in self.lines()]
