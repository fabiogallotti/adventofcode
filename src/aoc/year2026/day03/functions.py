def preprocessing(data):
    return {(x, y) for x, row in enumerate(data) for y, value in enumerate(row) if value == "#"}


def part_1(data):
    points = preprocessing(data)

    return find_squares(points)


def find_squares(points):
    count = 0
    for x1, y1 in points:
        for x2, y2 in points:
            if (
                x2 > x1
                and y2 > y1
                and x2 - x1 == y2 - y1
                and ((x1, y2) in points and (x2, y1) in points)
            ):
                count += 1
    return count


def part_2(data):
    points = preprocessing(data)

    return find_squares_not_axis_aligned(points)


def find_squares_not_axis_aligned(points):
    count = 0
    for x1, y1 in points:
        for x2, y2 in points:
            if (x1, y1) == (x2, y2):
                continue
            dx = x2 - x1
            dy = y2 - y1
            corner3 = (x2 - dy, y2 + dx)
            corner4 = (x1 - dy, y1 + dx)
            if corner3 in points and corner4 in points:
                count += 1
    return count // 4
