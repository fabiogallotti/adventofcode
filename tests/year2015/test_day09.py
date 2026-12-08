from aoc.year2015.day09.functions import part_1, part_2

EXAMPLE_1 = [
    "London to Dublin = 464",
    "London to Belfast = 518",
    "Dublin to Belfast = 141",
]


def test_part_1():
    assert part_1(EXAMPLE_1) == 605


def test_part_2():
    assert part_2(EXAMPLE_1) == 982
