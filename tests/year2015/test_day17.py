from aoc.year2015.day17.functions import part_1, part_2

EXAMPLE_1 = ["20", "15", "10", "5", "5"]


def test_part_1():
    assert part_1(EXAMPLE_1, 25) == 4


def test_part_2():
    assert part_2(EXAMPLE_1, 25) == 3
