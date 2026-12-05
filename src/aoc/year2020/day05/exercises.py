from aoc.functions.read_input import read_input
from aoc.inputs.path import PATH

from .functions import find_missing_seat_id, find_seat_ids

data = read_input(f"{PATH}/2020/day05.txt")

seat_ids = find_seat_ids(data)

print(f"First part: {max(seat_ids)}")

print(f"Second part: {find_missing_seat_id(seat_ids)}")
