from aoc.year2015.day18.functions import part_1, part_2

EXAMPLE_1 = [".#.#.#", "...##.", "#....#", "..#...", "#.#..#", "####.."]


def test_part_1():
    assert part_1(EXAMPLE_1, 4) == 4


def test_part_2():
    assert part_2(EXAMPLE_1, 5) == 17
