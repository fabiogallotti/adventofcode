from aoc.year2026.day05.functions import part_1, part_2

EXAMPLE_1 = ["[9] [*9] [/2] [1->9] [oct] [bksp]"]


def test_part_1():
    assert part_1(EXAMPLE_1) == 4268


def test_part_2():
    assert part_2(EXAMPLE_1) == 35332647
