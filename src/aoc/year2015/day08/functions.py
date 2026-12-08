from ast import literal_eval


def part_1(data):
    return sum(len(line) - len(literal_eval(line)) for line in data)


def part_2(data):
    return sum(2 + line.count("\\") + line.count('"') for line in data)
