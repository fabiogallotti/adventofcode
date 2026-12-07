from aoc.functions.read_input import read_input
from aoc.inputs.path import PATH

from .functions import part_1, part_2

data = read_input(f"{PATH}/2026/day06.txt")

print(f"First part: {part_1(data)}")

print(f"Second part: {part_2(data, {'1': (47, 30), '2': (29, 59), '3': (56, 35)}, '2026')}")
