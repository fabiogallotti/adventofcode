DIRECTIONS = [
    (d_row, d_col) for d_row in (-1, 0, 1) for d_col in (-1, 0, 1) if (d_row, d_col) != (0, 0)
]


def preprocessing_data(data):
    return data.split() if isinstance(data, str) else list(data)


def part_1(data, steps=100):
    grid = preprocessing_data(data)
    size = len(grid)
    lights = lit_lights(grid)
    for _ in range(steps):
        lights = step(lights, size)
    return len(lights)


def lit_lights(grid):
    return {
        (row, col) for row, line in enumerate(grid) for col, char in enumerate(line) if char == "#"
    }


def step(lights, size):
    neighbor_count = {}
    for row, col in lights:
        for d_row, d_col in DIRECTIONS:
            r, c = row + d_row, col + d_col
            if 0 <= r < size and 0 <= c < size:
                neighbor_count[(r, c)] = neighbor_count.get((r, c), 0) + 1

    return {pos for pos, n in neighbor_count.items() if n == 3 or (n == 2 and pos in lights)}


def part_2(data, steps=100):
    grid = preprocessing_data(data)
    size = len(grid)
    corners = corners_of(size)
    lights = lit_lights(grid) | corners
    for _ in range(steps):
        lights = step(lights, size) | corners
    return len(lights)


def corners_of(size):
    last = size - 1
    return {(r, c) for r in (0, last) for c in (0, last)}
