from aoc.functions.read_input import read_input
from aoc.inputs.path import PATH

from .functions import game

data = read_input(f"{PATH}/2020/day15.txt")
data = data[0].split(",")
data = [int(elem) for elem in data]

print(f"First part: {game(data, 2020)}")

print(f"Second part: {game(data, 30000000)}")
