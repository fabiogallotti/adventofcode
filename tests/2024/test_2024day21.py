from aoc.year2024.day21.functions import part_1

EXAMPLE_1 = [
    "029A",
    "980A",
    "179A",
    "456A",
    "379A",
]


def test_part_1():
    assert part_1(EXAMPLE_1) == 126384
