from math import prod


def preprocess_input(data):
    return data


def part_1(data):
    values = {}

    for elem in data:
        elem = int(elem)
        if elem in values:
            values[elem] += 1
        else:
            values[elem] = 1

    sorted_values = dict(sorted(values.items(), key=lambda item: item[1], reverse=True)[:3]).keys()

    return prod(sorted_values)


def part_2(data):
    values = {}

    for elem in data:
        elem = int(elem)
        if elem in values:
            values[elem] += 1
        else:
            values[elem] = 1

    sorted_values = dict(sorted(values.items(), key=lambda item: item[1])[:3]).keys()

    return prod(sorted_values)
