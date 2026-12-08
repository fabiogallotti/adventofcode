DIRECTIONS = {
    ">": (1, 0),
    "<": (-1, 0),
    "^": (0, 1),
    "v": (0, -1),
}


def part_1(data):
    return len(set(visited_houses(data[0])))


def part_2(data):
    santa = visited_houses(data[0][::2])
    robo = visited_houses(data[0][1::2])
    return len(set(santa) | set(robo))


def visited_houses(moves):
    x = y = 0
    yield (x, y)
    for char in moves:
        dx, dy = DIRECTIONS[char]
        x += dx
        y += dy
        yield (x, y)
