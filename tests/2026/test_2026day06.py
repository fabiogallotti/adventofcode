from aoc.year2026.day06.functions import part_1, part_2

EXAMPLE_1 = ["7-8", "6-9,8", "1-4,6", "5-7,6,2", "9-2,4", "3-1", "8-3"]


def test_part_1():
    assert part_1(EXAMPLE_1) == 6


def test_part_2():
    assert part_2(EXAMPLE_1, {"1": (11, 20), "2": (10, 22), "3": (12, 20)}, "7") == "12,22"
