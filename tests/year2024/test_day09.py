from aoc.year2024.day09.functions import part_1, part_2

EXAMPLE_1 = ["2333133121414131402"]


def test_part_1():
    assert part_1(EXAMPLE_1) == 1928


def test_part_2():
    assert part_2(EXAMPLE_1) == 2858
