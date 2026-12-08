import itertools


def part_1(data):
    return next_password(data[0])


def part_2(data):
    return next_password(next_password(data[0]))


def increment(password):
    chars = list(password)
    i = len(chars) - 1
    while chars[i] == "z":
        chars[i] = "a"
        i -= 1
    chars[i] = chr(ord(chars[i]) + 1)
    return "".join(chars)


def skip_forbidden(password):
    return next(
        (
            password[:i] + chr(ord(char) + 1) + "a" * (len(password) - i - 1)
            for i, char in enumerate(password)
            if char in "iol"
        ),
        password,
    )


def has_straight(password):
    return any(
        ord(b) - ord(a) == 1 and ord(c) - ord(b) == 1
        for a, b, c in zip(password, password[1:], password[2:], strict=False)
    )


def has_two_pairs(password):
    pairs = {a for a, b in itertools.pairwise(password) if a == b}
    return len(pairs) >= 2


def is_valid(password):
    return has_straight(password) and has_two_pairs(password)


def next_password(password):
    while True:
        password = skip_forbidden(increment(password))
        if is_valid(password):
            return password
