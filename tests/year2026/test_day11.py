from aoc.year2026.day11.functions import part_1, part_2

EXAMPLE_1 = [
    "acc = acc + 48 if acc < 460",
    "acc = 1538 - acc",
    "acc = 2109 - acc if acc > 1055",
    "acc = acc + 513",
    "acc = acc + -8 if acc > 1554",
    "acc = 3937 - acc",
    "acc = 4773 - acc if acc > 2385",
    "acc = acc + 1 if acc > 2380",
    "acc = 4765 - acc if acc < 2382",
    "acc = acc + -1 if acc < 2384",
    "acc = 4769 - acc if acc < 2385",
    "acc = acc + -359",
]


def test_part_1():
    assert part_1(EXAMPLE_1) == 3545


def test_part_2():
    assert part_2(EXAMPLE_1) == 40
