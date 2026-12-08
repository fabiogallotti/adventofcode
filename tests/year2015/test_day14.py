from aoc.year2015.day14.functions import part_1, part_2

EXAMPLE_1 = [
    "Comet can fly 14 km/s for 10 seconds, but then must rest for 127 seconds.",
    "Dancer can fly 16 km/s for 11 seconds, but then must rest for 162 seconds.",
]


def test_part_1():
    assert part_1(EXAMPLE_1, 1000) == 1120


def test_part_2():
    assert part_2(EXAMPLE_1, 1000) == 689
