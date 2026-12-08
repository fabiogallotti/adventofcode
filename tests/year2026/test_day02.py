from aoc.year2026.day02.functions import part_1, part_2

EXAMPLE_1 = ["obbvb"]
EXAMPLE_2 = ["roygbv"]
EXAMPLE_3 = ["vbgyor"]
EXAMPLE_4 = ["vvvvvv"]


def test_part_1():
    assert part_1(EXAMPLE_1) == 16
    assert part_1(EXAMPLE_2) == 11
    assert part_1(EXAMPLE_3) == 30
    assert part_1(EXAMPLE_4) == 35


EXAMPLE_5 = ["rybryb"]
EXAMPLE_6 = ["vrvbvg"]
EXAMPLE_7 = ["groovyyoyo"]
EXAMPLE_8 = ["roygbvroygbvroygbv"]


def test_part_2():
    assert part_2(EXAMPLE_5) == 32
    assert part_2(EXAMPLE_6) == 33
    assert part_2(EXAMPLE_7) == 55
    assert part_2(EXAMPLE_8) == 103
