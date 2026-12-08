from itertools import groupby


def part_1(data, times=40):
    return len(apply_look_and_say(data[0], times))


def part_2(data, times=50):
    return len(apply_look_and_say(data[0], times))


def look_and_say(sequence):
    return "".join(f"{len(list(group))}{digit}" for digit, group in groupby(sequence))


def apply_look_and_say(sequence, times):
    for _ in range(times):
        sequence = look_and_say(sequence)
    return sequence
