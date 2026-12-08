from aoc.year2026.day01.functions import part_1, part_2

EXAMPLE_1 = [
    "57",
    "57",
    "55",
    "57",
    "76",
    "78",
    "57",
    "45",
    "43",
    "78",
    "43",
    "76",
    "43",
    "78",
    "57",
    "45",
    "57",
    "76",
    "43",
    "43",
    "76",
]


def test_part_1():
    assert part_1(EXAMPLE_1) == 186276


def test_part_2():
    assert part_2(EXAMPLE_1) == 193050
