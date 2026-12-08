from math import isqrt


def preprocessing_data(data):
    for elem in data:
        parts = elem.split(":")

        if parts[0] == "Seed":
            seed = parts[1].strip()
        elif "start" in parts[0]:
            start = int(parts[1].strip())
        elif "length" in parts[0]:
            length = int(parts[1].strip())

    return seed, start, length


def part_1(data):
    seed, start, length = preprocessing_data(data)
    return password(seed, start, length)


def part_2(data):
    seed, start, length = preprocessing_data(data)
    return password(seed, start + 100_000_000_000_000, length)


def char_at(seed: str, p: int) -> str:
    L = len(seed)
    while p >= L:
        r = p - L
        i = (isqrt(8 * r + 1) - 1) // 2
        j = r - i * (i + 1) // 2
        p = 2 * i - j
    return seed[p]


def password(seed: str, start: int, length: int) -> str:
    return "".join(char_at(seed, k) for k in range(start - 1, start - 1 + length))
