TICKER = {
    "children": 3,
    "cats": 7,
    "samoyeds": 2,
    "pomeranians": 3,
    "akitas": 0,
    "vizslas": 0,
    "goldfish": 5,
    "trees": 3,
    "cars": 2,
    "perfumes": 1,
}


def preprocessing_data(data):
    sues = {}
    for line in data:
        name, _, rest = line.partition(": ")
        number = int(name.split()[1])
        props = {}
        for item in rest.split(", "):
            key, value = item.split(": ")
            props[key] = int(value)
        sues[number] = props
    return sues


def part_1(data):
    for number, props in preprocessing_data(data).items():
        if all(TICKER[k] == v for k, v in props.items()):
            return number


def part_2(data):
    for number, props in preprocessing_data(data).items():
        if all(cases(k, v) for k, v in props.items()):
            return number


def cases(key, value):
    if key in ("cats", "trees"):
        return value > TICKER[key]
    if key in ("pomeranians", "goldfish"):
        return value < TICKER[key]
    return value == TICKER[key]
