def part_1(data):
    return sum(min_instructions(elem) for elem in data)


def min_instructions(string, fill="r"):
    n = len(string)
    for num in range(1, n + 1):
        block = [None] * num
        for i, char in enumerate(string):
            if char == "?":
                continue
            j = i % num
            if block[j] is None:
                block[j] = char
            elif block[j] != char:
                break
        else:
            return num


def part_2(data):
    data = "".join(data)

    return min_instructions(data)
