def preprocessing_data(data):
    instructions = []
    for line in data:
        parts = line.split()
        if not parts:
            continue
        condition = (parts[7], int(parts[8])) if len(parts) > 8 else ()
        if parts[2] == "acc":
            instructions.append(("add", int(parts[4]), condition))
        else:
            instructions.append(("sub", int(parts[2]), condition))
    return instructions


def part_1(data):
    data = preprocessing_data(data)
    acc = 2026
    for op, value, condition in data:
        if not condition_holds(acc, condition):
            continue
        acc = acc + value if op == "add" else value - acc
    return acc


def condition_holds(acc, condition):
    if not condition:
        return True
    symbol, limit = condition
    return acc < limit if symbol == "<" else acc > limit


def part_2(data, item=2026):
    ranges = [(item, item)]
    INF = 10**18

    for op, value, condition in reversed(preprocessing_data(data)):
        if op == "add":
            undone = [(a - value, b - value) for a, b in ranges]
        else:
            undone = [(value - b, value - a) for a, b in ranges]

        if condition:
            symbol, limit = condition
            if symbol == "<":
                runs, skipped = (-INF, limit - 1), (limit, INF)
            else:
                runs, skipped = (limit + 1, INF), (-INF, limit)
            undone = restrict(undone, *runs) + restrict(ranges, *skipped)

        ranges = merge(undone)

    return sum(hi - lo + 1 for lo, hi in ranges)


def merge(ranges):
    merged = []
    for lo, hi in sorted(r for r in ranges if r[0] <= r[1]):
        if merged and lo <= merged[-1][1] + 1:
            merged[-1] = (merged[-1][0], max(merged[-1][1], hi))
        else:
            merged.append((lo, hi))
    return merged


def restrict(ranges, lo, hi):
    return [(max(a, lo), min(b, hi)) for a, b in ranges]
