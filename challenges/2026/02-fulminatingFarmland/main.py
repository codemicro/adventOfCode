import sys
from itertools import cycle
from collections import Counter


WAYPOINTS = "roygbv"


def one(instr: str):
    program = instr

    path = cycle(WAYPOINTS)
    next(path)  # the waypoint we start on doesn't count

    counter = 0
    for target in program:
        while True:
            counter += 1
            if next(path) == target:
                break
    
    return counter


# NEXT_INSTRUCTIONS = {x: (WAYPOINTS[i+1:] + WAYPOINTS[:i] + x)[::-1] for i, x in enumerate(WAYPOINTS)}


def sort_program(program: str) -> str:
    key = WAYPOINTS[0] + WAYPOINTS[1:][::-1]
    return "".join(sorted(program, key=lambda x: key.find(x)))


def two(instr: str):
    return one(sort_program(instr))
    # program = Counter(instr)
    # path = cycle(WAYPOINTS)

    # counter = 0
    # current = next(path)
    
    # while program.total() != 0:
    #     target = next(x for x in NEXT_INSTRUCTIONS[current] if program[x] != 0)
    #     program[target] -= 1

    #     while True:
    #         counter += 1
    #         current = next(path)
    #         if current == target:
    #             break

    # return counter            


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