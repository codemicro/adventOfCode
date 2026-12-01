import sys
from collections import defaultdict
from functools import reduce
from operator import mul


def parse(instr: str) -> list[int]:
    return [int(x) for x in instr.splitlines()]


def run(instr: str, reverse: bool) -> int:
    numbers = parse(instr)
    totals = defaultdict(lambda: 0)
    for number in numbers:
        totals[number] += 1

    top_three = [
        x[0] for x in sorted(totals.items(), key=lambda x: x[1], reverse=reverse)[:3]
    ]
    return reduce(mul, top_three)


def one(instr: str) -> int:
    return run(instr, True)


def two(instr: str):
    return run(instr, False)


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
