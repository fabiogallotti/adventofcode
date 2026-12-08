from itertools import accumulate


def part_1(data):
    return data[0].count("(") - data[0].count(")")


def part_2(data) -> int:
    STEP = {"(": 1, ")": -1}
    steps = (STEP.get(c, 0) for c in data[0])
    for position, floor in enumerate(accumulate(steps), start=1):
        if floor == -1:
            return position
