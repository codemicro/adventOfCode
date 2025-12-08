import sys
from collections import defaultdict
from typing import NamedTuple, Union


class Coordinate(NamedTuple):
    x: int
    y: int

    def __add__(self, arg: Union["Coordinate", tuple[int, int]]) -> "Coordinate":
        return Coordinate(self.x + arg[0], self.y + arg[1])


def parse(instr: str) -> tuple[Coordinate, dict[Coordinate, str], int]:
    start = None
    res = {}
    for y, line in enumerate(instr.splitlines()):
        for x, char in enumerate(line):
            match char:
                case "S":
                    start = Coordinate(x, y)
                case "^":
                    res[Coordinate(x, y)] = "^"
    assert start is not None, "input must include a start position"
    return start, res, y


def one(instr: str) -> int:
    start, grid, max_y = parse(instr)

    splits = 0
    beams = {start}
    for _ in range(max_y + 1):
        new_beams = set()
        for beam in beams:
            if grid.get(beam + (0, 1)) == "^":
                splits += 1
                new_beams.add(beam + (1, 1))
                new_beams.add(beam + (-1, 1))
            else:
                new_beams.add(beam + (0, 1))
        beams = new_beams

    return splits


def two(instr: str) -> int:
    start, grid, max_y = parse(instr)

    beams = {start: 1}
    for _ in range(max_y + 1):
        new_beams = defaultdict(lambda: 0)
        for beam in beams:
            count = beams[beam]
            if grid.get(beam + (0, 1)) == "^":
                new_beams[beam + (1, 1)] += count
                new_beams[beam + (-1, 1)] += count
            else:
                new_beams[beam + (0, 1)] += count
        beams = new_beams

    return sum(beams[x] for x in beams)


def _debug(*args, **kwargs):
    kwargs["file"] = sys.stderr
    print(*args, **kwargs)


if __name__ == "__main__":
    if len(sys.argv) < 2 or sys.argv[1] not in ["1", "2"]:
        print("Missing day argument", file=sys.stderr)
        sys.exit(1)
    inp = sys.stdin.read().strip()
    if sys.argv[1] == "1":
        print(one(inp))
    else:
        print(two(inp))
