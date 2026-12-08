from itertools import pairwise, permutations


def preprocessing_data(data):
    distances = {}
    for line in data:
        a, _, b, _, distance = line.split()
        distances[a, b] = distances[b, a] = int(distance)
    return distances


def route_lengths(data):
    distances = preprocessing_data(data)
    cities = {city for city, _ in distances}
    return [sum(distances[leg] for leg in pairwise(route)) for route in permutations(cities)]


def part_1(data):
    return min(route_lengths(data))


def part_2(data):
    return max(route_lengths(data))
