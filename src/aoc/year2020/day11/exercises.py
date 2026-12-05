from aoc.functions.read_input import read_input
from aoc.inputs.path import PATH

from .functions import solve_problem

data = read_input(f"{PATH}/2020/day11.txt")
data = [list(elem) for elem in data]

print(f"First part: {solve_problem(1, data)}")

print(f"Second part: {solve_problem(2, data)}")
