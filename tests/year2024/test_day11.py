from aoc.year2024.day11.functions import part_1, part_2

EXAMPLE_1 = ["125 17"]


def test_part_1():
    assert part_1(EXAMPLE_1) == 55312


def test_part_2():
    assert part_2(EXAMPLE_1) == 65601038650482
