from itertools import combinations


def preprocessing_input(data):
    return [int(x) for x in data]


def part_1(data, target=150):
    containers = preprocessing_input(data)
    ways = [0] * (target + 1)
    ways[0] = 1

    for size in containers:
        for liters in range(target, size - 1, -1):
            ways[liters] += ways[liters - size]

    return ways[target]


def part_2(data, target=150):
    containers = preprocessing_input(data)
    for k in range(1, len(containers) + 1):
        if n := sum(sum(s) == target for s in combinations(containers, k)):
            return n
