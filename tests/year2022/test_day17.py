from aoc.year2022.day17.functions import part_1, part_2

EXAMPLE_1 = [">>><<><>><<<>><>>><<<>>><<<><<<>><>><<>>"]


def test_part_1():
    assert part_1(EXAMPLE_1) == 3068


def test_part_2():
    assert part_2(EXAMPLE_1) == 1514285714288
