from aoc.year2015.day16.functions import part_1, part_2

EXAMPLE_1 = [
    "Sue 1: cats: 1, trees: 9",
    "Sue 2: children: 3, cats: 7, perfumes: 1",
    "Sue 3: goldfish: 6",
    "Sue 4: cats: 8, pomeranians: 2",
]


def test_part_1():
    assert part_1(EXAMPLE_1) == 2


def test_part_2():
    assert part_2(EXAMPLE_1) == 4
