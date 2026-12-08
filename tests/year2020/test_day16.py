from aoc.year2020.day16.functions import part_1

EXAMPLE_1 = [
    "class: 1-3 or 5-7",
    "row: 6-11 or 33-44",
    "seat: 13-40 or 45-50",
    "",
    "your ticket:",
    "7,1,14",
    "",
    "nearby tickets:",
    "7,3,47",
    "40,4,50",
    "55,2,20",
    "38,6,12",
]


def test_part_1():
    assert part_1(EXAMPLE_1) == 71
