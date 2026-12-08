from aoc.year2015.day10.functions import part_1

EXAMPLE_1 = ["1"]
EXAMPLE_2 = ["11"]
EXAMPLE_3 = ["21"]
EXAMPLE_4 = ["1211"]
EXAMPLE_5 = ["111221"]


def test_part_1():
    assert part_1(EXAMPLE_1, 1) == 2
    assert part_1(EXAMPLE_2, 1) == 2
    assert part_1(EXAMPLE_3, 1) == 4
    assert part_1(EXAMPLE_4, 1) == 6
    assert part_1(EXAMPLE_5, 1) == 6
