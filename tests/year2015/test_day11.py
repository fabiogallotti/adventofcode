from aoc.year2015.day11.functions import part_1

EXAMPLE_1 = ["abcdefgh"]
EXAMPLE_2 = ["ghijklmn"]


def test_part_1():
    assert part_1(EXAMPLE_1) == "abcdffaa"
    assert part_1(EXAMPLE_2) == "ghjaabcc"
