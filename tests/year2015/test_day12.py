from aoc.year2015.day12.functions import part_1, part_2

EXAMPLE_1 = ["[1,2,3]"]
EXAMPLE_2 = ['{"a":2,"b":4}']
EXAMPLE_3 = ["[[[3]]]"]
EXAMPLE_4 = ['{"a":{"b":4},"c":-1}']
EXAMPLE_5 = ['{"a":[-1,1]}']
EXAMPLE_6 = ['[-1,{"a":1}]']
EXAMPLE_7 = ["[]"]
EXAMPLE_8 = ["{}"]


def test_part_1():
    assert part_1(EXAMPLE_1) == 6
    assert part_1(EXAMPLE_2) == 6
    assert part_1(EXAMPLE_3) == 3
    assert part_1(EXAMPLE_4) == 3
    assert part_1(EXAMPLE_5) == 0
    assert part_1(EXAMPLE_6) == 0
    assert part_1(EXAMPLE_7) == 0
    assert part_1(EXAMPLE_8) == 0


EXAMPLE_9 = ['[1,{"c":"red","b":2},3]']
EXAMPLE_10 = ['{"d":"red","e":[1,2,3,4],"f":5}']
EXAMPLE_11 = ['[1,"red",5]']


def test_part_2():
    assert part_2(EXAMPLE_1) == 6
    assert part_2(EXAMPLE_9) == 4
    assert part_2(EXAMPLE_10) == 0
    assert part_2(EXAMPLE_11) == 6
