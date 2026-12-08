from aoc.year2015.day07.functions import part_1

EXAMPLE_1 = [
    "123 -> x",
    "456 -> y",
    "x AND y -> d",
    "x OR y -> e",
    "x LSHIFT 2 -> f",
    "y RSHIFT 2 -> g",
    "NOT x -> h",
    "NOT y -> i",
    "x -> a",
]


def test_part_1():
    assert part_1(EXAMPLE_1) == 123
