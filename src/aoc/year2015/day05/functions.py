import itertools

VOWELS = "aeiou"
FORBIDDEN = ("ab", "cd", "pq", "xy")


def part_1(data):
    return sum(is_nice_v1(line) for line in data)


def has_three_vowels(s):
    return sum(char in VOWELS for char in s) >= 3


def has_double_letter(s):
    return any(a == b for a, b in itertools.pairwise(s))


def has_forbidden(s):
    return any(bad in s for bad in FORBIDDEN)


def has_pair_twice(s):
    return any(s.find(s[i : i + 2], i + 2) != -1 for i in range(len(s) - 1))


def has_gap_repeat(s):
    return any(a == b for a, b in zip(s, s[2:], strict=False))


def is_nice_v1(s):
    return has_three_vowels(s) and has_double_letter(s) and not has_forbidden(s)


def part_2(data):
    return sum(is_nice_v2(line) for line in data)


def is_nice_v2(s: str) -> bool:
    return has_pair_twice(s) and has_gap_repeat(s)
