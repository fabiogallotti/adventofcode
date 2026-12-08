from aoc.year2026.day08.functions import part_1, part_2

EXAMPLE_1 = ["Seed: abcde", "Password start: 60", "Password length: 8"]


def test_part_1():
    assert part_1(EXAMPLE_1) == "dceacbed"


def test_part_2():
    assert part_2(EXAMPLE_1) == "edebcaac"
