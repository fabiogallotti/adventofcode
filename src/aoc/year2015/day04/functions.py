import hashlib
from itertools import count


def part_1(data):
    return starting_zeros(data[0], 5)


def part_2(data):
    return starting_zeros(data[0], 6)


def starting_zeros(key: str, zeros: int) -> int:
    prefix = "0" * zeros
    base = hashlib.md5(key.encode())

    for n in count(1):
        h = base.copy()
        h.update(str(n).encode())
        if h.hexdigest().startswith(prefix):
            return n
