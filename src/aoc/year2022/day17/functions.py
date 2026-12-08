SHAPES = [
    [(0, 0), (1, 0), (2, 0), (3, 0)],  # horizontal bar
    [(1, 0), (0, 1), (1, 1), (2, 1), (1, 2)],  # plus
    [(0, 0), (1, 0), (2, 0), (2, 1), (2, 2)],  # L (mirrored)
    [(0, 0), (0, 1), (0, 2), (0, 3)],  # vertical bar
    [(0, 0), (1, 0), (0, 1), (1, 1)],  # square
]


def preprocessing_data(data):
    return data[0].strip()


def free(shape, x, y, filled):
    return all(0 <= x + a < 7 and y + b >= 0 and (x + a, y + b) not in filled for a, b in shape)


def simulate(jets, rocks):
    filled = set()
    tops = [0] * 7
    height = j = i = bonus = 0
    seen = {}
    while i < rocks:
        shape = SHAPES[i % 5]
        x, y = 2, height + 3
        while True:
            dx = 1 if jets[j] == ">" else -1
            j = (j + 1) % len(jets)
            if free(shape, x + dx, y, filled):
                x += dx
            if free(shape, x, y - 1, filled):
                y -= 1
            else:
                break
        for a, b in shape:
            filled.add((x + a, y + b))
            tops[x + a] = max(tops[x + a], y + b + 1)
        height = max(tops)
        i += 1

        key = (i % 5, j, tuple(height - t for t in tops))
        if key in seen and not bonus:
            prev_i, prev_height = seen[key]
            cycles = (rocks - i) // (i - prev_i)
            bonus = cycles * (height - prev_height)
            i += cycles * (i - prev_i)
        seen[key] = (i, height)
    return height + bonus


def part_1(data):
    return simulate(preprocessing_data(data), 2022)


def part_2(data):
    return simulate(preprocessing_data(data), 1_000_000_000_000)
