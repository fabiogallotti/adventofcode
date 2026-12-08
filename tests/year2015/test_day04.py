from aoc.year2015.day04.functions import part_1

EXAMPLE_1 = ["abcdef"]
EXAMPLE_2 = ["pqrstuv"]


def test_part_1():
    assert part_1(EXAMPLE_1) == 609043
    assert part_1(EXAMPLE_2) == 1048970
