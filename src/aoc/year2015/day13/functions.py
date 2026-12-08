import itertools
from itertools import permutations


def preprocessing_data(data):
    happiness = {}
    for line in data:
        parts = line.rstrip(".").split()
        person, act, units, neighbor = parts[0], parts[2], int(parts[3]), parts[-1]
        if act == "lose":
            units = -units
        happiness.setdefault(person, {})[neighbor] = units
    return happiness


def part_1(data):
    happiness = preprocessing_data(data)
    first, *rest = happiness

    return max(total_change([first, *perm], happiness) for perm in permutations(rest))


def total_change(order, happiness):
    return sum(happiness[a][b] + happiness[b][a] for a, b in itertools.pairwise(order + order[:1]))


def part_2(data):
    happiness = preprocessing_data(data)
    for person in happiness:
        happiness[person]["Me"] = 0
    happiness["Me"] = {person: 0 for person in happiness if person != "Me"}

    first, *rest = happiness
    return max(total_change([first, *perm], happiness) for perm in permutations(rest))
