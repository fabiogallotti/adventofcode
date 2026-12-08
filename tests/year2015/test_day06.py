from aoc.year2015.day06.functions import part_1, part_2

EXAMPLE_1 = ["turn on 0,0 through 999,999"]
EXAMPLE_2 = ["toggle 0,0 through 999,0"]
EXAMPLE_3 = ["turn on 0,0 through 999,999", "turn off 499,499 through 500,500"]


def test_part_1():
    assert part_1(EXAMPLE_1) == 1_000_000
    assert part_1(EXAMPLE_2) == 1_000
    assert part_1(EXAMPLE_3) == 999_996


EXAMPLE_4 = ["turn on 0,0 through 0,0"]
EXAMPLE_5 = ["toggle 0,0 through 999,999"]


def test_part_2():
    assert part_2(EXAMPLE_4) == 1
    assert part_2(EXAMPLE_5) == 2000000
