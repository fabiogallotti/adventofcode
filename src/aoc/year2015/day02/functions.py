def preprocessing_data(data):
    return [tuple(map(int, elem.split("x"))) for elem in data]


def part_1(data):
    data = preprocessing_data(data)
    return sum(calculate_area(elem) for elem in data)


def part_2(data):
    data = preprocessing_data(data)
    return sum(calculate_ribbon(elem) for elem in data)


def calculate_area(box):
    l, w, h = box[0], box[1], box[2]

    return 2 * l * w + 2 * w * h + 2 * h * l + min(l * w, w * h, h * l)


def calculate_ribbon(box):
    l, w, h = box[0], box[1], box[2]

    min_face = min(2 * l + 2 * w, 2 * l + 2 * h, 2 * w + 2 * h)
    volume = l * w * h
    return min_face + volume
