from aoc.year2015.day08.functions import part_1, part_2

EXAMPLE_1 = ['""', '"abc"', '"aaa\\"aaa"', '"\\x27"']


def test_part_1():
    assert part_1(EXAMPLE_1) == 12


def test_part_2():
    assert part_2(EXAMPLE_1) == 19
