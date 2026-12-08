from aoc.year2015.day15.functions import part_1, part_2

EXAMPLE_1 = [
    "Butterscotch: capacity -1, durability -2, flavor 6, texture 3, calories 8",
    "Cinnamon: capacity 2, durability 3, flavor -2, texture -1, calories 3",
]


def test_part_1():
    assert part_1(EXAMPLE_1) == 62842880


def test_part_2():
    assert part_2(EXAMPLE_1) == 57600000
