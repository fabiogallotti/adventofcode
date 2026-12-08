import numpy as np

GRID_SIZE = 1000


def preprocessing_data(data):
    instructions = []
    for elem in data:
        action, start, _, end = elem.replace("turn ", "").split()
        x1, y1 = map(int, start.split(","))
        x2, y2 = map(int, end.split(","))
        instructions.append((action, x1, y1, x2, y2))
    return instructions


def part_1(data):
    data = preprocessing_data(data)
    return apply_instructions(data, change_part_1)


def part_2(data):
    data = preprocessing_data(data)
    return apply_instructions(data, change_part_2)


def apply_instructions(instructions, change):
    lights = np.zeros((GRID_SIZE, GRID_SIZE), dtype=np.int32)

    for action, x1, y1, x2, y2 in instructions:
        area = lights[x1 : x2 + 1, y1 : y2 + 1]
        lights[x1 : x2 + 1, y1 : y2 + 1] = change(action, area)

    return int(lights.sum())


def change_part_1(action, area):
    if action == "on":
        return 1
    elif action == "off":
        return 0
    return 1 - area


def change_part_2(action, area):
    if action == "on":
        return area + 1
    elif action == "off":
        return np.maximum(area - 1, 0)
    return area + 2
