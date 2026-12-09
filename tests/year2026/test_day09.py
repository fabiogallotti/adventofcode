from aoc.year2026.day09.functions import part_1, part_2

EXAMPLE_1 = [
    "...#..",
    "......",
    "F...F.",
    "L..7..",
    "......",
    "...#..",
]
EXAMPLE_2 = [
    "F-7",
    "|#|",
    "L-J",
]
EXAMPLE_3 = [
    "..........",
    ".|.F..|...",
    "..|....-..",
    "...L.F-..J",
    "L...#...-.",
    ".....-...|",
    "..7#L..|..",
    "|.........",
    "..||..-.-.",
    "..........",
]


def test_part_1():
    assert part_1(EXAMPLE_1) == 290521
    assert part_1(EXAMPLE_2) == 50104
    assert part_1(EXAMPLE_3) == 1853455


EXAMPLE_4 = [
    "F-7#F7",
    "L.....",
    "F..JF.",
    "L..7..",
    "F.....",
    "L-J#LJ",
]


def test_part_2():
    assert part_2(EXAMPLE_4) == 662985
    assert part_2(EXAMPLE_3) == 2663193
