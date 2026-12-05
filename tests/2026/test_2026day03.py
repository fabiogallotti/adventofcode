from aoc.year2026.day03.functions import part_1, part_2

EXAMPLE_1 = ["#...#", ".....", ".....", ".....", "#...#"]
EXAMPLE_2 = [".##..", ".##.#", ".....", "#.##.", "..##."]
EXAMPLE_3 = ["#.#.#", ".....", "#.#.#", ".....", "#.#.#"]
EXAMPLE_4 = ["#####", "#####", "#####", "#####", "#####"]


def test_part_1():
    assert part_1(EXAMPLE_1) == 1
    assert part_1(EXAMPLE_2) == 2
    assert part_1(EXAMPLE_3) == 5
    assert part_1(EXAMPLE_4) == 30


EXAMPLE_5 = ["..#..", ".....", "#...#", ".....", "..#.."]
EXAMPLE_6 = ["..#....", "....#..", ".#....#", "...#...", "#....#.", "..#....", "....#.."]
EXAMPLE_7 = ["#.###", ".##.#", "##.##", ".#.#.", ".##.#"]
EXAMPLE_8 = ["#######", "#######", "#######", "#######", "#######", "#######", "#######"]


def test_part_2():
    assert part_2(EXAMPLE_5) == 1
    assert part_2(EXAMPLE_6) == 6
    assert part_2(EXAMPLE_7) == 5
    assert part_2(EXAMPLE_8) == 196
