import json


def preprocessing_data(data):
    return json.loads(data[0])


def part_1(data):
    return total(preprocessing_data(data))


def total(node, skip_red=False):
    if isinstance(node, int):
        return node
    if isinstance(node, list):
        return sum(total(item, skip_red) for item in node)
    if isinstance(node, dict):
        if skip_red and "red" in node.values():
            return 0
        return sum(total(item, skip_red) for item in node.values())
    return 0


def part_2(data):
    return total(preprocessing_data(data), skip_red=True)
